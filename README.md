# 🕉️ BHOOLA GAMING

A Stake.com-like online casino platform with psychedelic Shiva theme.

## Games

- 🎲 **DICE** - Roll over/under target number
- 🎯 **PLINKO** - Drop ball through pegs (like Stake)
- 💣 **MINES** - Click tiles, avoid bombs
- 🎈 **LIMBO** - Grow multiplier then cash out
- ✈️ **AVIATOR** - Cash out before crash

## Quick Start (Local)

```bash
cd bhoolagaming
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5002

## Deploy to Vercel

1. Create a new repository on GitHub
2. Push this code:
```bash
git remote add origin https://github.com/YOUR_USERNAME/bhoolagaming.git
git branch -M main
git push -u origin main
```

3. Go to https://vercel.com
4. Import the repository
5. Deploy!

## Tech Stack

- 🎯 Flask (Python)
- 🕉️ Psychedelic Shiva theme
- 🔊 Web Audio API for sounds

## License

MIT