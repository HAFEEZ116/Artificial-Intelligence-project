"""App ki saari styling (CSS) yahan hai."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;700&display=swap');
html, body, .stApp, .stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp button {
    font-family: 'IBM Plex Sans', 'Segoe UI', sans-serif;
}
.block-container { max-width: 1100px; padding-top: 3.5rem; }
.hero { border-bottom: 1px solid #2B4053; padding-bottom: 1.2rem; margin-bottom: 1.5rem; }
.hero h1 { font-size: 2.3rem; margin: 0; padding: 0; }
.hero p { color: #93A7B8; margin: .5rem 0 0; }
.result { border-left: 6px solid var(--tone); background: #172635;
          border-radius: 4px 14px 14px 4px; padding: 1.2rem 1.4rem; margin-bottom: 1.2rem; }
.result h2 { color: var(--tone); margin: 0; padding: 0; font-size: 1.6rem; }
.result .score { font-size: 3rem; font-weight: 700; line-height: 1.3; }
.result span, .bar-label { color: #93A7B8; }
.bar-label { display: flex; justify-content: space-between; margin-top: .8rem; }
.bar { height: 10px; background: #2B4053; border-radius: 5px; overflow: hidden; }
.bar div { height: 100%; background: var(--tone); }
.empty { border: 1px dashed #2B4053; border-radius: 14px; color: #93A7B8;
         text-align: center; padding: 4rem 1.5rem; }
.stButton button, .stFormSubmitButton button { width: 100%; font-weight: 700; }
</style>
"""
