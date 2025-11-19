class Enemy:

    def __init__(self, walk_speed, walk_animation, blocks_walk, animation_speed, idle_png):
        self.WALK_SPEED = walk_speed
        self.WALK_ANIMATION_SPEED = walk_animation 
        self.BLOCKS_WALK = blocks_walk
        self.ANIMATION_SPEED = animation_speed
        self.IDLE = idle_png