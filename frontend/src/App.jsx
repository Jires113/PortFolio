import { useState, useEffect } from 'react'
import Header from './components/Header'
import Hero from './components/Hero'
import Skills from './components/Skills'
import Projects from './components/Projects'
import Experience from './components/Experience'
import Education from './components/Education'
import Contact from './components/Contact'
import Chatbot from './components/Chatbot'

const API_BASE = '/api'

export default function App() {
  const [portfolio, setPortfolio] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetch(`${API_BASE}/portfolio`)
      .then((res) => {
        if (!res.ok) throw new Error('Erreur chargement portfolio')
        return res.json()
      })
      .then((data) => {
        setPortfolio(data)
        setError(null)
      })
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false))
  }, [])

  if (loading) {
    return (
      <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--text-muted)' }}>Chargement du portfolio…</p>
      </div>
    )
  }

  if (error) {
    return (
      <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center', padding: 20 }}>
        <p style={{ color: '#ef4444' }}>
          {error}. Vérifiez que le backend FastAPI tourne sur le port 8000.
        </p>
      </div>
    )
  }

  const profile = portfolio?.profile || {}
  const skills = portfolio?.skills || []
  const projects = portfolio?.projects || []
  const experience = portfolio?.experience || []
  const education = portfolio?.education || []

  return (
    <>
      <Header profile={profile} />
      <main>
        <Hero profile={profile} />
        <Skills skills={skills} />
        <Projects projects={projects} />
        <Experience experience={experience} />
        <Education education={education} />
        <Contact profile={profile} />
      </main>
      <Chatbot apiBase={API_BASE} />
    </>
  )
}
