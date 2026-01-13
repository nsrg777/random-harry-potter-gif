from PIL import Image
import argparse

# List the input image files in the order you want them in the GIF
filenames = ['download.gif', 'download (1).gif', 'download (2).gif']

parser = argparse.ArgumentParser(description='Create an animated GIF from images.')
parser.add_argument('--duration-ms', type=int, default=800, help='Frame duration in milliseconds (default: 800)')
parser.add_argument('--output', type=str, default='team.gif', help='Output GIF filename')
args = parser.parse_args()

frames = []
for fname in filenames:
  img = Image.open(fname)
  frames.append(img.convert('RGBA'))

if not frames:
  raise SystemExit('No input images found')

# Save as animated GIF. duration is milliseconds per frame.
frames[0].save(
  args.output,
  save_all=True,
  append_images=frames[1:],
  duration=args.duration_ms,
  loop=0,
  optimize=True,
)