import { Moon, Sun } from 'lucide-react'
import { useState } from 'react'

export function ThemeSwitch() {
  const [light, setLight] = useState(document.documentElement.dataset.theme === 'light')
  const label = light ? 'Включить тёмную тему' : 'Включить светлую тему'

  function toggle() {
    const theme = light ? 'dark' : 'light'
    document.documentElement.dataset.theme = theme
    setLight(!light)
    try {
      localStorage.setItem('theme', theme)
    } catch {}
  }

  return (
    <button className="theme" type="button" aria-label={label} title={label} onClick={toggle}>
      <Sun size={18} />
      <Moon size={18} />
    </button>
  )
}
