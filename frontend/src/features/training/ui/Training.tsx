import { ArrowRight, Check, CornerDownLeft, Eye, Lightbulb, Trophy } from 'lucide-react'
import { ThemeSwitch } from '../../../app/ThemeSwitch'
import { Chameleon } from './Chameleon'
import { Landscape } from './Landscape'
import { useTraining } from '../model/useTraining'
import './training.css'

export function Training() {
  const { inputRef, level, word, answer, edit, result, score, busy, error, done, run } = useTraining()
  const next = Boolean(result) || !word
  return (
    <>
      <header>
        <div className="brand"><Chameleon />Leximo</div>
        <div className="score"><Trophy size={18} /><span>Верно за занятие</span><b>{score}</b></div>
        <ThemeSwitch />
      </header>
      <main>
        <h1>Тренировка слов</h1>
        <div className="levels" role="group" aria-label="Уровень английского">
          {['A1', 'A2', 'B1', 'B2', 'C1', 'C2'].map(item => (
            <button type="button" key={item} aria-pressed={level === item}
              disabled={busy || level === item} onClick={() => run('next', item)}>
              {item}
            </button>
          ))}
        </div>
        <form onSubmit={event => {
          event.preventDefault()
          void run(next ? 'next' : 'check')
        }}>
          <section className="prompt">
            <Landscape />
            <div className="direction">Русский <ArrowRight size={16} /> Английский</div>
            <h2 style={{ fontSize: `clamp(20px, ${126 / Math.max(word?.russian.length ?? 12, 1)}cqi, var(--word-size))` }}>{word?.russian ?? (busy ? 'Загрузка…' : 'Слово недоступно')}</h2>
          </section>
          <div className="controls">
            <label htmlFor="answer">Твой перевод</label>
            <input ref={inputRef} id="answer" data-status={result?.status} value={answer} autoComplete="off"
              lang="en" autoCapitalize="off" spellCheck={false} maxLength={128}
              placeholder="Введи слово на английском" readOnly={busy || !word}
              onChange={event => edit(event.target.value)} />
            <output htmlFor="answer" className={error ? 'wrong' : result?.status}>
              {!error && result && (result.status === 'correct' ? <Check /> : <Lightbulb />)}
              {error || result?.message}
            </output>
            <button className="primary" disabled={busy || (!next && !answer.trim())}>
              {result ? 'Следующее слово' : word ? 'Проверить' : 'Повторить'}
              {result ? <ArrowRight /> : <CornerDownLeft size={18} />}
            </button>
            <footer>
              <button type="button" disabled={busy || !word || done} onClick={() => run('reveal')}>
                <Eye size={19} />Показать ответ
              </button>
              <button type="button" disabled={busy || !word || done} onClick={() => run('next')}>
                Пропустить<ArrowRight size={18} />
              </button>
            </footer>
          </div>
        </form>
      </main>
    </>
  )
}
