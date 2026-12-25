import tkinter as tk
import random


WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
SPEED = 100
MAX_BARRIERS = 6  


score = 0
direction = 'Right'
game_over = False
food = (0, 0)
barriers = []  


root = tk.Tk()
root.title("Змейка с Барьерами")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()


snake = [(100, 100), (80, 100), (60, 100)]


def create_food():
    global food
    while True:
        fx = random.randrange(0, WIDTH, CELL_SIZE)
        fy = random.randrange(0, HEIGHT, CELL_SIZE)
        food = (fx, fy)
        # Еда не должна быть на змейке И на барьерах
        if food not in snake and food not in barriers:
            break


def update_barriers():
    global barriers
    
    
    if len(barriers) < MAX_BARRIERS:
        while True:
            bx = random.randrange(0, WIDTH, CELL_SIZE)
            by = random.randrange(0, HEIGHT, CELL_SIZE)
            new_barrier = (bx, by)
            
            
            if (new_barrier not in snake and 
                new_barrier != food and 
                new_barrier not in barriers):
                barriers.append(new_barrier)
                break
    else:
        
        index_to_move = random.randint(0, len(barriers) - 1)
        
        while True:
            bx = random.randrange(0, WIDTH, CELL_SIZE)
            by = random.randrange(0, HEIGHT, CELL_SIZE)
            new_pos = (bx, by)
            
            
            if (new_pos not in snake and new_pos != food and 
                new_pos not in barriers):
                barriers[index_to_move] = new_pos
                break


for _ in range(MAX_BARRIERS):
    update_barriers()


def draw():
    canvas.delete("all")
    
    
    for segment in snake:
        x, y = segment
        canvas.create_rectangle(x, y, x + CELL_SIZE, y + CELL_SIZE, fill="green", outline="")
        
    
    canvas.create_rectangle(*food, food[0] + CELL_SIZE, food[1] + CELL_SIZE, fill="red", outline="")
    
    
    for b in barriers:
        canvas.create_rectangle(*b, b[0] + CELL_SIZE, b[1] + CELL_SIZE, fill="yellow", outline="red")
    
   
    canvas.create_text(10, 10, anchor="nw", text=f"Score: {score}", fill="white", font=("Arial", 14))


def move():
    global score, game_over
    
    if game_over:
        return

    head_x, head_y = snake[0]

   
    if direction == "Up": head_y -= CELL_SIZE
    elif direction == "Down": head_y += CELL_SIZE
    elif direction == "Left": head_x -= CELL_SIZE
    elif direction == "Right": head_x += CELL_SIZE

    new_head = (head_x, head_y)

  
    if (head_x < 0 or head_x >= WIDTH or 
        head_y < 0 or head_y >= HEIGHT or 
        new_head in snake[1:] or 
        new_head in barriers):  
        game_over = True
        canvas.create_text(WIDTH / 2, HEIGHT / 2, text="GAME OVER", fill="red", font=("Arial", 24))
        canvas.create_text(WIDTH / 2, HEIGHT / 2 + 30, text=f"Final Score: {score}", fill="white", font=("Arial", 16))
        return

    
    snake.insert(0, new_head)

  
    if new_head == food:
        score += 1
        create_food()
        update_barriers()  
    else:
        snake.pop()

    draw()
    root.after(SPEED, move)


def on_key_press(event):
    global direction
    key = event.keysym
    if key == "Up" and direction != "Down": direction = "Up"
    elif key == "Down" and direction != "Up": direction = "Down"
    elif key == "Left" and direction != "Right": direction = "Left"
    elif key == "Right" and direction != "Left": direction = "Right"

root.bind("<Key>", on_key_press)


draw()
move()
root.mainloop()