import { createRoot } from 'react-dom/client'
import '@fontsource-variable/manrope'
import './styles.css'
import { Training } from '../features/training/ui/Training'

createRoot(document.getElementById('root')!).render(<Training />)
