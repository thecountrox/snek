## what we have so far:
- Frame Buffer handling
- Runtime Terminal Spacing

## what we need:
- game logic
- game ticking

erata:
what we have so far is the barebones to make a snek game

we need our game to display a snake at a random point in startup
we need to randomly pick one more point and place our fruit
once our user consumes the fruit we spawn another fruit that is not on our snake
we also increase the size of the snake by 1
we have to render this snake also it has to turn properly (jesus)
at every frame we have to check if the user has colided with themself (or any obstacle) {we do this every frame because there are way too many things to check  for like self collision (which can happen due to user error or hitting across screen side teleports \[going out side the screen and coming back\])}
every 5th fruit should be a big fruit with a game tick timer (like 10 turns before expire) which gives the snek size based on ticks left / 2 
depending on the size of the snek the total time given to the user to grab the special fruit decreases (figure out the increment for it) but it has a min value it cant go below

## shit for later
- levels
- score display
- collision blocks