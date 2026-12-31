# MiniLibX Python cheat sheet

Quick reference for the `mlx` Python wrapper used by this project. The Python
wrapper sometimes returns tuples where the underlying C API writes through
pointers; examples below show the Python return values.

## Initialize and create a window

```python
from mlx import Mlx

mlx = Mlx()
mlx_ptr = mlx.mlx_init()
if mlx_ptr is None:
    raise RuntimeError("MLX initialization failed")

window_ptr = mlx.mlx_new_window(mlx_ptr, 800, 600, "PAC-MAN")
if window_ptr is None:
    mlx.mlx_release(mlx_ptr)
    raise RuntimeError("Window creation failed")
```

The window origin is `(0, 0)` at its upper-left corner; x increases to the
right and y increases downward.

## Draw directly

```python
mlx.mlx_pixel_put(mlx_ptr, window_ptr, x, y, color)
mlx.mlx_string_put(mlx_ptr, window_ptr, x, y, color, "text")
mlx.mlx_clear_window(mlx_ptr, window_ptr)
```

Direct pixel drawing is convenient but slow for many pixels. For a full
frame, draw into an image and put the image in the window.

## Images

```python
image = mlx.mlx_new_image(mlx_ptr, width, height)
pixels, bits_per_pixel, bytes_per_line, pixel_format = mlx.mlx_get_data_addr(image)
mlx.mlx_put_image_to_window(mlx_ptr, window_ptr, image, x, y)
mlx.mlx_destroy_image(mlx_ptr, image)
```

The returned `pixels` value is a writable memory view. Use
`bytes_per_line` to move between rows; do not assume rows are tightly packed.
`bits_per_pixel` and `pixel_format` describe the image's pixel layout.

Load an image from a file:

```python
image, width, height = mlx.mlx_xpm_file_to_image(mlx_ptr, "sprite.xpm")
# The wrapper also provides mlx_png_file_to_image(...).
if image is not None:
    mlx.mlx_put_image_to_window(mlx_ptr, window_ptr, image, x, y)
```

XPM is the preferred format for this project. The Python loader returns
`(image, width, height)`; check `image` for `None` before using it.

## Event loop and callbacks

```python
mlx.mlx_key_hook(window_ptr, on_key, param)
mlx.mlx_mouse_hook(window_ptr, on_mouse, param)
mlx.mlx_expose_hook(window_ptr, on_expose, param)
mlx.mlx_loop_hook(mlx_ptr, on_idle, param)
mlx.mlx_loop(mlx_ptr)
```

Callbacks have these arguments:

| Hook | Callback arguments | Notes |
|---|---|---|
| `mlx_key_hook` | `(keycode, param)` | Key release |
| `mlx_mouse_hook` | `(button, x, y, param)` | Mouse button press |
| `mlx_expose_hook` | `(param)` | Window needs redraw |
| `mlx_loop_hook` | `(param)` | Called when there are no pending events |

The event loop keeps running until `mlx_loop_exit(mlx_ptr)` is called, usually
from a callback. Keep Python references to callbacks alive for as long as
they are registered.

For additional X11-style events:

```python
mlx.mlx_hook(window_ptr, event, event_mask, callback, param)
```

Common event numbers are `2` key press, `3` key release, `4` button press,
`5` button release, `6` pointer motion, and `33` window close. Event support
can vary by backend.

## Input, screen, and synchronization helpers

```python
status, x, y = mlx.mlx_mouse_get_pos(window_ptr)
mlx.mlx_mouse_move(window_ptr, x, y)
mlx.mlx_mouse_hide(mlx_ptr)
mlx.mlx_mouse_show(mlx_ptr)
mlx.mlx_do_key_autorepeatoff(mlx_ptr)
mlx.mlx_do_key_autorepeaton(mlx_ptr)
status, width, height = mlx.mlx_get_screen_size(mlx_ptr)
mlx.mlx_do_sync(mlx_ptr)
mlx.mlx_sync(mlx_ptr, Mlx.SYNC_WIN_FLUSH, window_ptr)
```

`mlx_mouse_get_pos` and `mlx_get_screen_size` return a status value followed
by their output values. For `mlx_sync`, the wrapper defines
`SYNC_IMAGE_WRITABLE`, `SYNC_WIN_FLUSH`, and `SYNC_WIN_COMPLETED`.

## Colors and common Linux keycodes

Use an opaque alpha byte in ARGB colors:

```python
WHITE = 0xFFFFFFFF
BLACK = 0xFF000000
RED = 0xFFFF0000
GREEN = 0xFF00FF00
BLUE = 0xFF0000FF
YELLOW = 0xFFFFFF00
```

Common Linux keycodes: Escape `65307`, Enter `65293`, Space `32`, Up `65362`,
Down `65364`, Left `65361`, and Right `65363`.

## Cleanup

When the loop exits, destroy images and the window before releasing the MLX
connection:

```python
mlx.mlx_destroy_window(mlx_ptr, window_ptr)
mlx.mlx_release(mlx_ptr)
```


## sheet sheet

```
INIT
  mlx_ptr = mlx.mlx_init()
  mlx.mlx_release(mlx_ptr)

WINDOW
  win_ptr = mlx.mlx_new_window(mlx_ptr, w, h, "title")
  mlx.mlx_clear_window(mlx_ptr, win_ptr)       # fill black
  mlx.mlx_destroy_window(mlx_ptr, win_ptr)

DRAW DIRECT (slow)
  mlx.mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)
  mlx.mlx_string_put(mlx_ptr, win_ptr, x, y, color, "text")

IMAGES (fast)
  img = mlx.mlx_new_image(mlx_ptr, w, h)
  data, bpp, sl, fmt = mlx.mlx_get_data_addr(img)
  mlx.mlx_put_image_to_window(mlx_ptr, win_ptr, img, x, y)
  mlx.mlx_destroy_image(mlx_ptr, img)

LOAD FILES
  img, w, h = mlx.mlx_xpm_file_to_image(mlx_ptr, "file.xpm")  # recommended
  img, w, h = mlx.mlx_png_file_to_image(mlx_ptr, "file.png")  # unreliable

LOOP & EVENTS
  mlx.mlx_loop(mlx_ptr)                         # starts loop, never returns
  mlx.mlx_loop_exit(mlx_ptr)                    # exit from inside a hook
  mlx.mlx_key_hook(win_ptr, fn(key,p), param)   # key released
  mlx.mlx_mouse_hook(win_ptr, fn(btn,x,y,p), p) # mouse click
  mlx.mlx_expose_hook(win_ptr, fn(p), param)     # window needs redraw
  mlx.mlx_loop_hook(mlx_ptr, fn(p), param)       # every frame

GENERIC HOOK (all events)
  mlx.mlx_hook(win_ptr, x_event, x_mask, fn, param)
  # x_event: 2=KeyPress  3=KeyRelease  4=BtnPress  5=BtnRelease
  #           6=Motion    7=Enter       8=Leave     33=WindowClose

MOUSE UTILS
  mlx.mlx_mouse_hide(mlx_ptr)
  mlx.mlx_mouse_show(mlx_ptr)
  mlx.mlx_mouse_move(mlx_ptr, x, y)
  ret, x, y = mlx.mlx_mouse_get_pos(mlx_ptr)

KEYBOARD UTILS
  mlx.mlx_do_key_autorepeatoff(mlx_ptr)
  mlx.mlx_do_key_autorepeaton(mlx_ptr)

SCREEN
  ret, w, h = mlx.mlx_get_screen_size(mlx_ptr)

SYNC
  mlx.mlx_do_sync(mlx_ptr)
  mlx.mlx_sync(mlx_ptr, Mlx.SYNC_IMAGE_WRITABLE, img)
  mlx.mlx_sync(mlx_ptr, Mlx.SYNC_WIN_FLUSH, win)
  mlx.mlx_sync(mlx_ptr, Mlx.SYNC_WIN_COMPLETED, win)

COLORS  0xAARRGGBB
  WHITE=0xFFFFFFFF  BLACK=0xFF000000  RED=0xFFFF0000
  GREEN=0xFF00FF00  BLUE=0xFF0000FF   YELLOW=0xFFFFFF00

KEY CODES (Linux)
  ESC=65307  Enter=65293  Space=32
  Up=65362   Down=65364   Left=65361  Right=65363
  'a'=97     'z'=122      '0'=48      '1'=49
  ```