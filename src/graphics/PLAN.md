Pac-Man Minimal graphics plan
Phase 1 MLX setup
- [x] Make MLX work in Codespaces with Python 3.10.
- [x] Create the game window.
- [x] Implement the rendering loop.
- [X] Handle keyboard events and window closing.
Result: A working graphical window.
Phase 2 Game rendering
- [ ] Draw maze walls and corridors.
- [ ] Display Pac-Man and the four ghosts.
- [ ] Display Pac-gums and super Pac-gums.
- [ ] Update entity positions from the core logic.
- [ ] Add basic sprite animations.
Result: A recognizable Pac-Man game screen.
Phase 3 Required UI
- [ ] Main menu (Start, Highscores, Instructions, Exit).
- [ ] In-game HUD (score, lives, level, time).
- [ ] Pause menu (Resume, Main Menu).
- [ ] Game-over screen.
- [ ] Victory screen.
- [ ] Player name input for highscores.
Result: All mandatory graphical screens.
Phase 4 Integration and testing
- [ ] Connect graphics to the core logic.
- [ ] Connect keyboard input to the game.
- [ ] Test all screens and transitions.
- [ ] Verify rendering and resource cleanup.
- [ ] Verify MLX compatibility and Python 3.10.
Result: A complete, functional graphical interface satisfying the subject.




----------------------------------------------------------------------------------------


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