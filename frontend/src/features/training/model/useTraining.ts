import { useEffect, useRef, useState } from 'react'
import { words } from '../api/words'

type Action = 'next' | 'check' | 'reveal'
type Result = { status: 'correct' | 'typo' | 'wrong' | 'shown'; message: string }

export function useTraining() {
  const inputRef = useRef<HTMLInputElement>(null)
  const canScore = useRef(true)
  const [level, setLevel] = useState('A1')
  const [word, setWord] = useState<Awaited<ReturnType<typeof words.random>>>()
  const [answer, setAnswer] = useState('')
  const [result, setResult] = useState<Result>()
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const [score, setScore] = useState(0)
  const done = result?.status === 'correct' || result?.status === 'shown'

  async function run(action: Action, selected = level) {
    if (busy || (action !== 'next' && done)) return
    setBusy(true)
    setError('')
    try {
      if (action === 'next') {
        setWord(await words.random(selected, word?.id))
        canScore.current = true
        setLevel(selected)
        setAnswer('')
        setResult(undefined)
      } else if (word && action === 'reveal') {
        const { english } = await words.reveal(word.id)
        canScore.current = false
        setResult({ status: 'shown', message: 'Ответ: ' + english })
      } else if (word && answer.trim()) {
        const feedback = await words.check(word.id, answer)
        setResult(feedback)
        if (feedback.status === 'correct' && canScore.current) {
          canScore.current = false
          setScore(value => value + 1)
        }
      }
    } catch (reason) {
      setError(reason instanceof TypeError ? 'Нет связи с сервером.' : (reason as Error).message)
    } finally {
      setBusy(false)
    }
  }

  useEffect(() => { void run('next') }, [])

  useEffect(() => {
    if (busy || !word) return
    inputRef.current?.focus({ preventScroll: true })
    if (result?.status === 'shown') inputRef.current?.select()
  }, [busy, word, result])

  function edit(value: string) {
    setAnswer(value)
    setResult(undefined)
    setError('')
  }

  return { inputRef, level, word, answer, edit, result, score, busy, error, done, run }
}
