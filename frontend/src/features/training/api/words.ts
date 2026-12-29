import { request } from '../../../shared/api/request'

type Question = { id: number; russian: string }
type Feedback = { status: 'correct' | 'typo' | 'wrong'; message: string }

export const words = {
  random: (level: string, previous?: number) => {
    const params = new URLSearchParams({ level })
    if (previous) params.set('previous', String(previous))
    return request<Question>(`/words/random?${params}`)
  },
  reveal: (id: number) => request<Question & { english: string }>(`/words/${id}/answer`),
  check: (id: number, answer: string) => request<Feedback>(`/words/${id}/check`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ answer }),
  }),
}
