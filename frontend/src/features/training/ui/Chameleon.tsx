export function Chameleon() {
  return (
    <svg className="chameleon" viewBox="0 0 84 64" aria-hidden="true">
      <path d="M47 48C34 48 32 59 19 59C1 59 0 35 15 34C28 33 29 49 19 49C14 49 13 44 16 43"
        fill="none" stroke="var(--tail)" strokeWidth="7" strokeLinecap="round" />
      <path fill="var(--tail)" d="M28 52Q20 38 24 21L21 11Q20 4 28 3C41 1 50 6 59 13Q75 16 78 34C85 56 48 66 28 52Z" />
      <path fill="var(--scales)" d="M26 40Q29 28 26 10Q25 6 30 7Q46 8 55 17C73 15 79 32 79 40Q77 53 53 54Q31 54 26 40Z" />
      <path d="M29 12L37 15L30 21ZM38 11L46 15L40 19Z" fill="var(--tail)" />
      <path d="M38 43Q58 39 78 41Q74 55 53 54Q43 53 38 43Z" fill="#e1f6a0" />
      <path d="M46 46Q54 54 64 46" fill="none" stroke="#122d32" strokeWidth="3" strokeLinecap="round" />
      <g stroke="#12242d" strokeWidth="4" fill="#fffdf0">
        <path d="M24 28L33 31M53 30Q57 26 62 30" fill="none" />
        <circle cx="43" cy="31" r="11.5" />
        <circle cx="70" cy="30" r="11" />
      </g>
      <g fill="#12242d">
        <circle cx="46" cy="31" r="5.8" />
        <circle cx="72" cy="30" r="5.5" />
      </g>
      <g fill="white">
        <circle cx="47.5" cy="29" r="1.9" />
        <circle cx="73.5" cy="28" r="1.9" />
      </g>
    </svg>
  )
}
