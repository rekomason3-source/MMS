import { makeColors } from './make-colors.js'

// MMS brand: Yellow #FFDC0C, Navy #10203F, White #FFFFFF (mms-brand-guard §1)
export const { theme, problems } = makeColors({
  label: 'MMS',
  roles: { accent: '#FFDC0C', danger: '#c0392b', success: '#2e8b57', warning: '#e0a800', pro: '#3b5ba9' },
  light: {
    roles: { accent: '#10203F' },
    gray: {
      anchors: {
        'surface-0': '#eef1f6',
        'surface-1': '#ffffff',
        'surface-2': '#ffffff',
        'text-primary': '#10203F',
        'text-secondary': '#2c3d5e',
        'text-muted': '#4f5d78',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#0a1630',
        'surface-1': '#10203F',
        'surface-2': '#16284c',
        'surface-3': '#1a2d52',
        'text-primary': '#ffffff',
        'text-secondary': '#d6dcea',
        'text-muted': '#a9b4cc',
      },
    },
  },
})
