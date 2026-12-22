# kodla.sh d|m crf  -> page/film
k=$1; N=1080
nice ffmpeg -v error -y -i frames60/$k.mp4 -frames:v $N -c:v libx264 -preset slow -profile:v high -crf $2 -g 12 -keyint_min 12 -sc_threshold 0 -bf 0 -refs 3 -aq-mode 3 -threads 2 -x264-params rc-lookahead=12 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an -movflags +faststart page/film/$k.mp4
ffmpeg -v error -y -i page/film/$k.mp4 -vf "select=eq(n\,0)" -frames:v 1 -c:v libwebp -quality 84 page/film/$k.webp
ffmpeg -v error -y -ss 13.6 -i frames60/$k.mp4 -frames:v 1 -c:v libwebp -quality 88 page/film/son-$k.webp
ls -la page/film
