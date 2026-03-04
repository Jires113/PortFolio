import { useState } from 'react'

const links = [
  { id: 'hero', label: 'Accueil' },
  { id: 'skills', label: 'Compétences' },
  { id: 'projects', label: 'Projets' },
  { id: 'experience', label: 'Expérience' },
  { id: 'education', label: 'Formation' },
  { id: 'contact', label: 'Contact' },
]

export default function Header({ profile }) {
  const [open, setOpen] = useState(false)

  return (
    <header
      style={{
        position: 'sticky',
        top: 0,
        zIndex: 50,
        background: 'rgba(15, 15, 18, 0.9)',
        backdropFilter: 'blur(10px)',
        borderBottom: '1px solid var(--border)',
      }}
    >
      <div
        style={{
          maxWidth: 900,
          margin: '0 auto',
          padding: '1rem 1.5rem',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
        }}
      >
        <a href="#hero" style={{ fontWeight: 700, fontSize: '1.25rem', color: 'var(--text)' }}>
          {profile?.name || 'Portfolio'}
        </a>
        <nav>
          <button
            type="button"
            aria-label="Menu"
            onClick={() => setOpen(!open)}
            style={{
              display: 'flex',
              flexDirection: 'column',
              gap: 5,
              background: 'none',
              border: 'none',
              cursor: 'pointer',
              padding: 8,
            }}
          >
            <span style={{ width: 24, height: 2, background: 'var(--text)' }} />
            <span style={{ width: 24, height: 2, background: 'var(--text)' }} />
            <span style={{ width: 24, height: 2, background: 'var(--text)' }} />
          </button>
          <ul
            style={{
              display: open ? 'flex' : 'none',
              position: 'absolute',
              top: '100%',
              right: 0,
              left: 0,
              flexDirection: 'column',
              listStyle: 'none',
              background: 'var(--surface)',
              borderBottom: '1px solid var(--border)',
              padding: '1rem',
              gap: '0.5rem',
            }}
          >
            {links.map(({ id, label }) => (
              <li key={id}>
                <a
                  href={`#${id}`}
                  onClick={() => setOpen(false)}
                  style={{ display: 'block', padding: '0.5rem', color: 'var(--text)' }}
                >
                  {label}
                </a>
              </li>
            ))}
          </ul>
        </nav>
      </div>
    </header>
  )
}
