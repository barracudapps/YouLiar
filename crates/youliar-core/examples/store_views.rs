//! Joue une partie scénarisée et écrit les vues de chaque étape en JSON.
//! Sert aux captures du README (`scripts/docs/readme.sh`), réutilisées par les visuels du
//! Play Store (`scripts/store/promo.sh`) : les écrans montrent ainsi de vraies vues
//! produites par le moteur, pas des maquettes à la main.
//!
//! `cargo run -p youliar-core --example store_views -- <dossier>`

use rand::rngs::StdRng;
use rand::SeedableRng;
use youliar_core::game::{Action, Game, GameMode, InstructionMode, PlayerInfo, Settings, Stage, HOST_DEVICE};
use youliar_core::model::{Factor, Verdict};
use youliar_core::questions::Pack;

const PLAYERS: [(&str, &str, &str); 4] = [("lea", "Léa", "🦊"), ("hugo", "Hugo", "🐼"), ("ines", "Inès", "🦄"), ("malik", "Malik", "🐯")];

fn factor(key: &str, label: &str, description: &str, z: f32) -> Factor {
    Factor { key: key.into(), label: label.into(), description: description.into(), z, contribution: z * 0.4 }
}

/// Verdict plausible : la machine voit juste, sauf au troisième tour.
fn verdict(lie: bool, round: u32) -> Verdict {
    let says_lie = if round == 3 { !lie } else { lie };
    let (probability, factors) = if says_lie {
        (0.81, vec![
            factor("latency", "Temps de réponse", "plus long que d'habitude (+2.1σ)", 2.1),
            factor("pitch", "Hauteur de voix", "voix plus aiguë (+1.6σ)", 1.6),
            factor("heart_rate", "Pouls (caméra)", "pouls plus rapide (+1.3σ)", 1.3),
        ])
    } else {
        (0.22, vec![factor("rate", "Débit", "parle plus lentement (-0.9σ)", -0.9)])
    };
    Verdict {
        probability,
        index: (probability * 100.0) as u8,
        label: String::new(),
        is_lie: says_lie,
        factors,
        heart_rate: Some(if says_lie { 96.0 } else { 74.0 }),
        confidence: 0.74,
        speaker: None,
    }
}

fn main() {
    let dir = std::env::args().nth(1).expect("dossier de sortie");
    std::fs::create_dir_all(&dir).unwrap();
    std::fs::write(format!("{dir}/themes.json"), serde_json::to_string(youliar_core::themes::themes()).unwrap()).unwrap();
    let save = |g: &Game, name: &str| {
        let json = serde_json::to_string_pretty(&g.view_for(HOST_DEVICE)).unwrap();
        std::fs::write(format!("{dir}/{name}.json"), json).unwrap();
    };

    let mut g = Game::new(StdRng::seed_from_u64(7));
    let settings = Settings {
        game_name: "Soirée chez Léa".into(),
        mode: GameMode::Game,
        rounds_per_player: 1,
        instruction_mode: InstructionMode::Assigned,
        pack: Pack::Party,
        read_aloud: true,
        vote_seconds: 30,
        theme: "classic".into(),
    };
    g.apply(HOST_DEVICE, Action::UpdateSettings { settings: settings.clone() }).unwrap();
    let infos: Vec<PlayerInfo> = PLAYERS.iter().map(|(id, name, avatar)| PlayerInfo { id: (*id).into(), name: (*name).into(), avatar: (*avatar).into(), calibrated: true }).collect();
    g.apply(HOST_DEVICE, Action::AddPlayers { players: infos.clone() }).unwrap();
    save(&g, "lobby");
    g.apply(HOST_DEVICE, Action::Start).unwrap();

    let mut round = 0;
    while g.stage == Stage::Asking {
        round += 1;
        if round == 1 {
            save(&g, "asking");
        }
        g.apply(HOST_DEVICE, Action::ChooseQuestion { index: 0 }).unwrap();
        let r = g.round.clone().unwrap();
        let lie = r.lie.unwrap();
        g.apply(HOST_DEVICE, Action::StartAnswer).unwrap();
        if round == 1 {
            save(&g, "answering");
        }
        g.apply(HOST_DEVICE, Action::SubmitVerdict { verdict: verdict(lie, round) }).unwrap();
        if round == 1 {
            save(&g, "voting");
        }
        for (i, (id, _, _)) in PLAYERS.iter().enumerate().filter(|(_, (id, _, _))| *id != r.subject) {
            // Votes variés : la plupart voient juste, un joueur se trompe et parie.
            let right = !(i + round as usize).is_multiple_of(3);
            g.apply(HOST_DEVICE, Action::Vote { voter: (*id).into(), lie: if right { lie } else { !lie }, sure: i == 1 }).unwrap();
        }
        if round == 1 {
            save(&g, "reveal");
        }
        g.apply(HOST_DEVICE, Action::NextRound).unwrap();
    }
    if g.stage != Stage::Finished {
        g.apply(HOST_DEVICE, Action::EndGame).unwrap();
    }
    save(&g, "finished");

    // Histoire (agent du KGB) : prologue et premier chapitre, pour le README.
    let mut g = Game::new(StdRng::seed_from_u64(11));
    let story = Settings { theme: "kgb".into(), ..settings.clone() };
    g.apply(HOST_DEVICE, Action::UpdateSettings { settings: story }).unwrap();
    g.apply(HOST_DEVICE, Action::AddPlayers { players: infos.clone() }).unwrap();
    g.apply(HOST_DEVICE, Action::Start).unwrap();
    save(&g, "story_asking");

    // Mode libre : la salle d'interrogatoire, puis un verdict suivi d'un aveu.
    let mut g = Game::new(StdRng::seed_from_u64(13));
    let free = Settings { mode: GameMode::Free, ..settings };
    g.apply(HOST_DEVICE, Action::UpdateSettings { settings: free }).unwrap();
    g.apply(HOST_DEVICE, Action::AddPlayers { players: infos }).unwrap();
    g.apply(HOST_DEVICE, Action::Start).unwrap();
    save(&g, "free");
    let question = "As-tu déjà lu le journal intime de quelqu'un ?".to_string();
    g.apply(HOST_DEVICE, Action::Ask { subject: "hugo".into(), question, asker: Some("ines".into()) }).unwrap();
    g.apply(HOST_DEVICE, Action::StartAnswer).unwrap();
    g.apply(HOST_DEVICE, Action::SubmitVerdict { verdict: verdict(true, 1) }).unwrap();
    g.apply(HOST_DEVICE, Action::Confess { lie: true }).unwrap();
    save(&g, "free_reveal");
    eprintln!("{round} manches, vues dans {dir}");
}
