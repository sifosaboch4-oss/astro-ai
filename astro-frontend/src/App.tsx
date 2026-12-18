
import { useState } from 'react'
import './App.css'

function App() {
  const [language, setLanguage] = useState<'ar' | 'en'>('ar')
  const [prompt, setPrompt] = useState('')
  const [style, setStyle] = useState('cinematic')
  const [duration, setDuration] = useState('10')
  const [image, setImage] = useState<File | null>(null)

  const isArabic = language === 'ar'

  return (
    <main className="app">
      <nav className="navbar">
        <h1>ASTRO <span>AI</span></h1>
        <button onClick={() => setLanguage(isArabic ? 'en' : 'ar')}>
          {isArabic ? 'English' : 'العربية'}
        </button>
      </nav>

      <section className="hero">
        <div className="glow">✦</div>
        <p className="tag">NEXT GENERATION AI VIDEO</p>
        <h2>
          {isArabic ? 'حوّل خيالك إلى واقع' : 'Turn Your Imagination Into Reality'}
        </h2>
        <p className="subtitle">
          {isArabic
            ? 'اصنع فيديوهات سينمائية مذهلة باستخدام الذكاء الاصطناعي'
            : 'Create stunning cinematic videos with AI'}
        </p>
      </section>

      <section className="workspace" dir={isArabic ? 'rtl' : 'ltr'}>
        <h2>{isArabic ? 'أنشئ فيديو جديداً' : 'Create New Video'}</h2>

        <label>{isArabic ? 'صف الفيديو الذي تتخيله' : 'Describe your video'}</label>
        <textarea
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          placeholder={isArabic ? 'اكتب وصف الفيديو بالتفصيل...' : 'Describe your video in detail...'}
        />

        <label>{isArabic ? 'أسلوب الفيديو' : 'Video style'}</label>
        <select value={style} onChange={(e) => setStyle(e.target.value)}>
          <option value="cinematic">{isArabic ? 'سينمائي' : 'Cinematic'}</option>
          <option value="realistic">{isArabic ? 'واقعي' : 'Realistic'}</option>
          <option value="anime">{isArabic ? 'أنمي' : 'Anime'}</option>
          <option value="fantasy">{isArabic ? 'خيالي' : 'Fantasy'}</option>
          <option value="scifi">{isArabic ? 'خيال علمي' : 'Science Fiction'}</option>
        </select>

        <label>{isArabic ? 'مدة الفيديو' : 'Video duration'}</label>
        <select value={duration} onChange={(e) => setDuration(e.target.value)}>
          <option value="5">5 {isArabic ? 'ثوانٍ' : 'seconds'}</option>
          <option value="10">10 {isArabic ? 'ثوانٍ' : 'seconds'}</option>
          <option value="15">15 {isArabic ? 'ثوانٍ' : 'seconds'}</option>
        </select>

        <label>{isArabic ? 'صورة مرجعية للشخصية' : 'Character reference image'}</label>
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setImage(e.target.files?.[0] || null)}
        />
        {image && <p>{image.name}</p>}

        <button
          className="generate"
onClick={async () => {
  if (!prompt.trim()) {
    alert(isArabic ? 'يرجى كتابة وصف الفيديو أولاً' : 'Please describe your video first')
    return
  }

  try {
    const formData = new FormData()
    formData.append('prompt', prompt)
    formData.append('style', style)
    formData.append('duration', duration)

    if (image) {
      formData.append('image', image)
    }

    const response = await fetch('https://astro-ai-vjrm.onrender.com/api/video-requests', {
      method: 'POST',
      body: formData
    })

    const result = await response.json()

    if (!response.ok) {
      throw new Error(result.error || 'Request failed')
    }

    alert(isArabic ? 'استقبل الخادم طلبك بنجاح!' : 'Server received your request!')
  } catch (error) {
    alert(isArabic ? 'تعذر الاتصال بالخادم' : 'Could not connect to server')
  }
}}        
        >
          ✨ {isArabic ? 'إنشاء الفيديو' : 'Generate Video'}
        </button>
      </section>
<footer>ASTRO AI © 2026 — Your Imagination. Infinite Creation.</footer>
    </main>
  )
}

export default App

