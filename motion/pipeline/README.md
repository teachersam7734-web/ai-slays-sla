# Pipeline animation

Open this directory as a HyperFrames Studio project, or preview and render it locally with HyperFrames CLI 0.10.10. The composition is 1280 × 720, with a 9.5-second timeline.

```sh
npx --yes hyperframes@0.10.10 preview
npx --yes hyperframes@0.10.10 lint
npx --yes hyperframes@0.10.10 validate
npx --yes hyperframes@0.10.10 inspect
npx --yes hyperframes@0.10.10 render --format mp4 --fps 30 --output renders/pipeline.mp4
```

Convert the rendered video to a compact looping GIF with FFmpeg. Use a frame during the routing pause for the poster.

```sh
ffmpeg -i renders/pipeline.mp4 -vf "fps=15,scale=960:-2:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" -loop 0 ../../assets/pipeline.gif
ffmpeg -ss 3.8 -i renders/pipeline.mp4 -frames:v 1 -q:v 3 ../../assets/pipeline-poster.jpg
```

Barlow is distributed under the [SIL Open Font License](fonts/OFL-Barlow.txt).

[HyperFrames Studio](https://hyperframes.studio/studio) · [CLI and configuration](https://hyperframes.heygen.com/packages/cli)
