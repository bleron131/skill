# skill

Enthält den **find-skills**-Skill (Quelle: https://github.com/vercel-labs/skills, skills.sh).

Er liegt unter `.claude/skills/find-skills/SKILL.md` und wird dadurch in jeder
Claude-Code-Sitzung mit diesem Repository automatisch geladen.

Nutzung: z. B. „Finde einen Skill für Playwright-Tests“ – Claude sucht dann mit
`npx skills find <suchbegriff>` und installiert auf Wunsch mit `npx skills add <owner/repo@skill>`.
