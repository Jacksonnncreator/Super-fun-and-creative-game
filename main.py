import pygame
import random

#Step 1 : Game setting
WIDTH = 400
HEIGHT = 500
ROWS = 20
COLS = 10
BLOCK_SIZE = 22
FPS = 60
DROP_SPEED = 25
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
RED = (255, 0, 0)

SHAPES = [
    ([[0, 1, 0], [1, 1, 1]], (0, 0, 255)), #T
    ([[0, 1], [0, 1], [1, 1]], (255, 255, 0)), #J
    ([[1, 0], [1, 0], [1, 1]], (255, 0, 0)), #L
    ([[1, 1], [1, 1]], (0, 255, 0)), #2x2 block
    ([[0, 1], [1, 1], [1, 0]], (0, 0, 255)), #S
    ([[1, 0], [1, 1]], (157, 115, 196)), #Mini L
    ([[1], [1], [1]], (69, 29, 56)), #I
    ([[1, 1, 1, 1]], (190, 225, 159)), #Horizontal line
    ([[1]], (159, 210, 225)), #Dot
]

START_X = (WIDTH - COLS * BLOCK_SIZE) // 2
START_Y = 50


class Piece:
    def __init__(self):
        self.shape, self.color = random.choice(SHAPES)
        self.x = (COLS - len(self.shape[0])) // 2
        self.y = 0

    def get_blocks(self):
        blocks = []
        for row in range(len(self.shape)):
            for col in range(len(self.shape[row])):
                if self.shape[row][col] == 1:
                    blocks.append((self.x + col, self.y + row))
        return blocks

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]


class Tetris:
    def __init__(self):
        self.score = 0
        self.game_over = False
        self.grid = []
        for row in range(ROWS):
            self.grid.append([0] * COLS)

        self.current_piece = Piece()

    def check_collision(self):
        for x, y in self.current_piece.get_blocks():
            if x < 0 or x >= COLS or y < 0 or y >= ROWS:
                return True

            if self.grid[y][x] != 0:
                return True
        return False

    def move_left_or_move_right(self, direction):
        self.current_piece.x += direction
        if self.check_collision():
            self.current_piece.x -= direction

    def move_down(self):
        self.current_piece.y += 1
        if self.check_collision():
            self.current_piece.y -= 1
            self.lock_piece()

    def rotate_piece(self):
        old_shape = self.current_piece.shape
        old_x = self.current_piece.x
        self.current_piece.rotate()

        for offset in [0, 1, 2, -1, -2]:
            self.current_piece.x = old_x + offset
            if not self.check_collision():
                return

        self.current_piece.shape = old_shape
        self.current_piece.x = old_x

    def lock_piece(self):
        for x, y in self.current_piece.get_blocks():
            self.grid[y][x] = self.current_piece.color

        self.clear_full_rows()
        self.current_piece = Piece()

        if self.check_collision():
            self.game_over = True

    def clear_full_rows(self):
        remaining_rows = []
        for row in self.grid:
            if 0 in row:
                remaining_rows.append(row)
            else:
                self.score += 10

        while len(remaining_rows) < ROWS:
            remaining_rows.insert(0, [0] * COLS)

        self.grid = remaining_rows


def draw_block(screen, col, row, color):
    x = START_X + col * BLOCK_SIZE
    y = START_Y + row * BLOCK_SIZE
    pygame.draw.rect(screen, color, (x + 1, y + 1, BLOCK_SIZE - 2, BLOCK_SIZE - 2))


def draw_game(screen, game, font, big_font):
    screen.fill(WHITE)
    score_text = font.render(f"Score: {game.score}", True, BLACK)
    screen.blit(score_text, score_text.get_rect(center=(WIDTH // 2, 25)))

    for row in range(ROWS):
        for col in range(COLS):
            x = START_X + col * BLOCK_SIZE
            y = START_Y + row * BLOCK_SIZE
            pygame.draw.rect(screen, GRAY, (x, y, BLOCK_SIZE, BLOCK_SIZE), 1)

            if game.grid[row][col] != 0:
                draw_block(screen, col, row, game.grid[row][col])

    if not game.game_over:
        for x, y in game.current_piece.get_blocks():
            draw_block(screen, x, y, game.current_piece.color)
    else:
        pygame.draw.rect(screen, WHITE, (0, HEIGHT // 2 - 50, WIDTH, 100))
        title = big_font.render("GAME OVER", True, RED)
        hint = font.render("Press SPACE to restart", True, BLACK)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 18)))
        screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 22)))


#Game loop
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("TETRIS")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 22)
    big_font = pygame.font.SysFont("Arial", 36)

    game = Tetris()
    running = True
    frame_count = 0

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            elif event.type == pygame.KEYDOWN:
                if game.game_over:
                    if event.key == pygame.K_SPACE:
                        game = Tetris()
                        frame_count = 0
                elif event.key == pygame.K_LEFT:
                    game.move_left_or_move_right(-1)
                elif event.key == pygame.K_RIGHT:
                    game.move_left_or_move_right(1)
                elif event.key == pygame.K_UP:
                    game.rotate_piece()

        if not running:
            break

        if not game.game_over:
            frame_count += 1
            keys = pygame.key.get_pressed()

            if frame_count >= DROP_SPEED or keys[pygame.K_DOWN]:
                game.move_down()
                frame_count = 0

        draw_game(screen, game, font, big_font)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
