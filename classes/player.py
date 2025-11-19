class Player:

    def __init__(self, start_position):
        self.IDLE = 'player/idle/hero_idle_0'
        self.GRAVITY = 1
        self.Y_SPEED_START = 0 
        self.X_SPEED_START = 0 
        self.JUMP_FORCE = -16 
        self.X_SPEED = 4 

        self.PLAYER_IDLE_SPEED = 0.1
        self.PLAYER_WALK_SPEED = 0.1
        self.PLAYER_JUMP_SPEED = 0.1

        self.PLAYER_START_POSITION = start_position

    def animation_images_list(self, folder, actor, animation, list_size):
        # Começamos criando uma lista vazia
        images_list=[]
        # Percorremos cada índice do menor que o tamanho da lista
        for i in range(list_size):
            # Acrescentamos na lista cada imagem no formato indicado
            images_list.append(f'{folder}/{actor}_{animation}_{i}')

        return images_list