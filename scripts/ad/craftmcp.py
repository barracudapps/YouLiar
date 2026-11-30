"""Client MCP minimal (JSON-RPC sur stdio) pour piloter les Craft Apps d'ArtCraft."""
import base64
import json
import subprocess


class Mcp:
    def __init__(self, argv):
        self.p = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
        self.n = 0
        self.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "youliar-ad", "version": "1"}})
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")

    def rpc(self, method, params):
        self.n += 1
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}) + "\n")
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("le serveur MCP s'est arrêté")
            msg = json.loads(line)
            if msg.get("id") == self.n:
                break
        if "error" in msg:
            raise RuntimeError(f"{method}: {msg['error']}")
        return msg["result"]

    def tool(self, name, **args):
        r = self.rpc("tools/call", {"name": name, "arguments": args})
        if r.get("isError"):
            raise RuntimeError(f"{name} {json.dumps(args)[:400]} : {r['content'][0].get('text')}")
        return r

    def json(self, name, **args):
        """Résultat texte d'un outil, décodé en JSON quand c'en est."""
        text = "".join(c.get("text", "") for c in self.tool(name, **args)["content"] if c["type"] == "text")
        try:
            return json.loads(text)
        except ValueError:
            return text

    def run(self, cid, **params):
        return self.json("command_run", id=cid, params=params)

    def png(self, name, path, **args):
        for c in self.tool(name, **args)["content"]:
            if c["type"] == "image":
                open(path, "wb").write(base64.b64decode(c["data"]))
                return path
        raise RuntimeError(f"{name} : pas d'image")

    def close(self):
        self.p.stdin.close()
        self.p.wait()
