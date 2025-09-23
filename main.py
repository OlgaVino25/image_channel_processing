from PIL import Image
import os

image_path = 'monro.jpg'


def get_next_number(prefix='new_', extension='.jpg'):
    counter = 1
    while os.path.exists(f'{prefix}{counter}{extension}'):
        counter += 1
    return counter

next_number = get_next_number()
output_filename = f'new_{next_number}.jpg'

image = Image.open(image_path)

red, green, blue = image.split()

cropped_r = red.crop((100, 0, red.width, red.height))
cropped_re = red.crop((50, 0, red.width - 50, red.height))

blended_r = Image.blend(cropped_r, cropped_re, 0.2)

cropped_b = blue.crop((0, 0, blue.width - 100, blue.height)) 
cropped_bl = blue.crop((50, 0, blue.width - 50, blue.height))

blended_b = Image.blend(cropped_b, cropped_bl, 0.5)

cropped_g = green.crop((50, 0, green.width - 50, green.height))

new_image = Image.merge('RGB', (blended_r, cropped_g, blended_b))
new_image.save(output_filename)

print(f"Результат сохранен как: {output_filename}")
