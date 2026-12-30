Phase 2  Game Rendering

Phase 2.1 Render the maze
- [ ] Receive the maze grid from the core logic / maze generator.
- [ ] Draw walls and corridors using a consistent tile size.
- [ ] Center the board in the game window where practical.
Done when: The complete maze is visible and the wall/corridor layout matches the supplied grid.
Phase 2.2 Render Pacgums
- [ ] Draw small Pacgums in the corridors, using the positions supplied by the game state.
- [ ] Draw the four larger super-Pacgums in the maze corners.
- [ ] Stop drawing a Pacgum when the game state marks it as eaten.
Done when: Remaining Pacgums and super-Pacgums appear in the correct cells and disappear when removed from the state.
Phase 2.3 Render Pac-Man and ghosts
- [ ] Display Pac-Man at the position supplied by the game state (initially the maze centre).
- [ ] Display all four ghosts at their supplied positions (initially the maze corners).
- [ ] Give the ghosts distinguishable colours or sprites.
- [ ] Update their displayed positions when the game state changes.
Done when: Pac-Man and all four ghosts are visible and follow the positions provided by the core logic.
Phase 2.4 Connect rendering to the core state
- [ ] Agree on a simple state interface with the core team: maze, Pac-Man position/direction, ghost positions/states, and remaining Pacgums.
- [ ] Call the renderer with the current state, for example renderer.draw(game_state).
- [ ] Keep movement, collisions, ghost AI, scoring, and pellet consumption in the core logic.
Done when: The graphics display updates from the latest game state without implementing game rules in the renderer.
Phase 2.5 Basic animation (only after the static screen works)
- [ ] Add a minimal Pac-Man mouth animation.
- [ ] Add a simple ghost animation only if it is straightforward with the available sprites.