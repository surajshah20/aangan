# Aangan

Concept site by RASH Studio: a tower of forty homes above Phewa Lake, each with its own courtyard, to buy or rent.

Live demo: https://aangan-two-iota.vercel.app

Run it: in `site/`, `npm install`, then `npm run dev` to work on it or `npm run build` for the `dist/` folder.

- `site/src/`: the website. `homes.js` holds the forty homes, prices and the buy or rent sums. `ring.js` turns the tower, `pano.js` draws the rooms, `main.js` holds the steps and words.
- `site/public/v/`: the finished pictures. `h` and `l` are the tower in two sizes, `z` holds distances, `k` the drone flight to each floor, `p` the rooms, `f` the open floors seen from above. `l`, `z` and `k` hold several pictures to a file; `ring.js` cuts them up. Never recompress `z` or the files starting with `z` in `k`.
- `render/`: the tower and landscape in Blender (Python, needs `bpy` 5.x). `home/`: the show home, the open floors and the rooms. `shared/`: helpers from an earlier project. `render_all.sh` runs everything, about eleven hours on four cores.
- `render/path.py` is the drone's route and `render/fly.py` renders it.
- `encode.py`, `depth.py`, `fly_encode.py`, `ring_pack.py` and `fly_pack.py` pack the renders for the web.
- `ph/get.py` downloads the Poly Haven models and textures (CC0); the names are in `used-models.txt` and `used-textures.txt`. They are not in this zip because of their size.
- `data/`: the ground, from open elevation tiles.
- `case/` and `kit/`: the case study page and the folder for the RASH Studio website.
- `site/qa.cjs`: browser tests. Run `npx vite preview --port 5198`, then `node qa.cjs 1` to `node qa.cjs 6`.
