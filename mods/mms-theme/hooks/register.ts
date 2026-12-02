import type { Register } from 'claude-code'

import { problems, theme } from './colors'

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(l => l.startsWith("Desktop won't paint"))
    if (unpainted !== undefined) $.ui.toast(unpainted)

    const set = await $.theme.set({
      colors: theme,
    })
    if (!set.isDrawn) $.ui.status(set.reason)
    return next(e)
  })
}
