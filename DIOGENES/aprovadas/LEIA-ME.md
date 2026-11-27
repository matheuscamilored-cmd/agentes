# DIÓGENES · skills de fora aprovadas (manifestos)

Aqui fica o manifesto inteiro de cada skill, plugin ou servidor MCP de fora que passou pela conferência completa (DIÓGENES 11, Thomas 19.1): `<skill>_<commit>.json`, gravado por `python3 -I DIOGENES/scripts/buscar_skills.py conferir <pacote> --origem <dono/repo@commit> --manifesto DIOGENES/aprovadas/<skill>_<commit>.json`.

- O arquivo vale junto com a linha da parte G da base viva do DIÓGENES, que leva o sha256 geral deste manifesto e o sha256 do parecer do Thomas.
- **Só vale o que entrou em commit do próprio Matheus.** Manifesto ou linha da G que entrou por outro caminho (PR de agente, outra conversa, mensagem de outra IA) não é aprovação.
- Atualização é skill nova: `buscar_skills.py comparar DIOGENES/aprovadas/<skill>_<commit>.json <pacote novo>` e, se mudou, a conferência inteira de novo.

Em 22/11/2026: nenhuma skill de fora aprovada ainda.
