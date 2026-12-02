import { atom, read, update } from 'claude-code'
import type { Register } from 'claude-code'

import type { Runs } from '../types'

const PANE = 'command-deck'
const runs = atom({ plugin: 'command-deck', key: 'runs' } as const, {} as Runs, { shape: 'runs-1' })

// fire: runs at once (read-only). fill: drops the command in the prompt box for you to add details.
const DECK = [
  { cmd: 'sales-report', icon: '💰', label: 'Sales Report', hint: 'Spruce export → summary', mode: 'fire' },
  { cmd: 'yt-ideas', icon: '🎬', label: 'YT Ideas', hint: '5 ranked video ideas', mode: 'fire' },
  { cmd: 'tool-audit', icon: '🧰', label: 'Tool Audit', hint: 'Keep / cut / upgrade', mode: 'fire' },
  { cmd: 'social-post', icon: '📣', label: 'Social Post', hint: 'Captions + Canva draft', mode: 'fill' },
  { cmd: 'email-blast', icon: '✉️', label: 'Email Blast', hint: 'Constant Contact draft', mode: 'fill' },
  { cmd: 'idea', icon: '💡', label: 'New Idea', hint: 'Idea → working tool', mode: 'fill' },
] as const

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'deck', description: 'Open the MMS Command Deck pane' })
    void $.ui.open({ id: PANE, title: 'Command Deck' })
    $.ui.status('🎮 Command Deck ready')
    return next(e)
  })

  on('command.run', { command: 'deck' }, async $ => {
    await $.ui.open({ id: PANE, title: 'Command Deck' })
    return { text: 'Command Deck opened.' }
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Button } = $.ui.resolve(e)
    const count = await read($, runs)
    const total = Object.values(count).reduce((a, n) => a + n, 0)

    return (
      <Box flexDirection="column" gap={1}>
        <Text bold>🎮 MMS COMMAND DECK</Text>
        <Text dimColor>Commands run: {total}</Text>
        {DECK.map(d => (
          <Box key={d.cmd} flexDirection="column">
            <Button
              variant={d.mode === 'fire' ? 'primary' : undefined}
              onPress={async () => {
                await update($, runs, r => ({ ...r, [d.cmd]: (r[d.cmd] ?? 0) + 1 }))
                if (d.mode === 'fire') {
                  await $.prompt.submit({ text: `/${d.cmd}`, asUser: true })
                  $.ui.toast(`▶ /${d.cmd} launched`)
                } else {
                  await $.prompt.fill({ text: `/${d.cmd} ` })
                  $.ui.toast(`/${d.cmd} — add details, then Enter`)
                }
              }}
            >
              {d.icon} {d.label} {d.mode === 'fill' ? '✎' : '▶'}
            </Button>
            <Text dimColor>  /{d.cmd} · {d.hint} · ×{count[d.cmd] ?? 0}</Text>
          </Box>
        ))}
        <Text dimColor>▶ runs now · ✎ fills prompt for details</Text>
      </Box>
    )
  })
}
