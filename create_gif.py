import imageio.v3 as iio
from pathlib import Path

script_dir = Path(__file__).resolve().parent
asset_dir = script_dir / 'Python_GIF'
filenames = [asset_dir / 'team-pic1.png', asset_dir / 'team-pic2.png']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite(script_dir / 'team.gif', images, duration=500, loop=0)
