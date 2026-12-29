import { memo } from 'react'

export const Landscape = memo(function Landscape() {
  return (
    <svg className="landscape" viewBox="0 0 640 220" preserveAspectRatio="none" aria-hidden="true">
      <defs>
        <linearGradient id="sky" x2="0" y2="1">
          <stop stopColor="var(--zenith)" />
          <stop offset="1" stopColor="var(--horizon)" />
        </linearGradient>
        <radialGradient id="halo">
          <stop stopColor="#ffe8aa" stopOpacity=".33" />
          <stop offset="1" stopColor="#fff4b1" stopOpacity="0" />
        </radialGradient>
        <path id="pine" d="M0 0l-4 14 2-1-5 12 3-1-6 13 4-2-7 14 11-2v7h4v-7l11 2-7-14 4 2-6-13 3 1-5-12 2 1z" />
      </defs>
      <path fill="url(#sky)" d="M0 0h640v220H0z" />
      <g className="stars" fill="#ffffeb">
        {Array.from({ length: 60 }, (_, i) =>
          <circle key={i} cx={(i * 197) % 640} cy={8 + (i * i * 19) % 130}
            r={i % 5 === 0 ? 1.2 : .7} opacity={.3 + i % 4 * .16} />)}
        <path d="M118 39l1.5 5 5 1.5-5 1.5-1.5 5-1.5-5-5-1.5 5-1.5zM449 19l1 4 4 1-4 1-1 4-1-4-4-1 4-1z" />
      </g>
      <circle cx="542" cy="61" r="95" fill="url(#halo)" />
      <circle cx="542" cy="61" r="23" fill="var(--sun)" />
      <path fill="var(--ridge)" d="M0 70l45 21 21-4 67 34 22-4 36 20 45 8 55 18 42-7 46 3 52-28 25-2 52-23 13 2 32-19 31 8 56-21v144H0z" />
      <path fill="var(--hill)" d="M0 96l26 7 30 18 26 3 50 18 40 5 38 14 47 7 48 16 81-13 44-15 37-3 72-33 42 1 59-23v122H0z" />
      <path fill="var(--forest)" d="M0 126Q82 145 121 171T297 207L455 184 640 121V220H0z" />
      {[false, true].map(right => (
        <g key={String(right)} transform={right ? 'translate(640 0) scale(-1 1)' : undefined}>
          {[0, 1].map(layer => (
            <g key={layer} fill={layer ? 'var(--near)' : 'var(--forest)'}>
              {Array.from({ length: 37 }, (_, i) => {
                const x = i * 6
                const height = (1 - i / 39) * (22 + (i * 31 + layer * 17 + Number(right) * 7) % 49)
                const base = 136 + 34 * layer + x * .37
                return <use key={i} href="#pine" transform={`translate(${x} ${base - height}) scale(${height / 54})`} />
              })}
            </g>
          ))}
          <path fill="var(--near)" d="M0 155Q78 191 152 206L263 220H0z" />
        </g>
      ))}
    </svg>
  )
})
