export type Runs = Record<string, number>

declare module 'claude-code' {
  interface PluginState {
    'command-deck': { runs: Shaped<Runs> }
  }
}
