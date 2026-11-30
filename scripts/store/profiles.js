// Profils factices des captures (Play Store et README).
module.exports = [
  ['lea', 'Léa', '🦊', 0.82, ['Temps de réponse', 'Hauteur de voix'], { pitch_hz: 212, latency_s: 1.4, speech_rate: 4.6, pauses_pct: 18 }, 68],
  ['hugo', 'Hugo', '🐼', 0.71, ['Silences', 'Pouls (caméra)'], { pitch_hz: 118, latency_s: 0.9, speech_rate: 5.1, pauses_pct: 12 }, 61],
  ['ines', 'Inès', '🦄', 0.64, ['Débit'], { pitch_hz: 198, latency_s: 1.1, speech_rate: 5.4, pauses_pct: 15 }, 72],
  ['malik', 'Malik', '🐯', null, [], {}, null],
].map(([id, name, avatar, reliability, tells, traits, hr], i) => ({
  id, name, avatar, calibrated: i < 3, camera_calibrated: i < 2, resting_hr: hr, answers_learned: [12, 7, 3, 0][i],
  has_voice: i < 3, traits, stats: { answers: 0, lies: 0, lies_caught: 0, machine_fooled: 0 }, reliability, tells,
}));
