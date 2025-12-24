#!/usr/bin/env python3
"""
Generate UML diagrams using matplotlib
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

def create_class_diagram():
    """Create UML Class Diagram"""
    fig, ax = plt.subplots(figsize=(18, 14))
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 14)
    ax.axis('off')

    # Title
    ax.text(9, 13.5, 'SuperMario Game - UML Class Diagram',
            ha='center', va='top', fontsize=18, fontweight='bold')

    # Helper function to draw a class box
    def draw_class(x, y, width, height, name, attributes, methods, color='lightblue'):
        # Class box
        box = FancyBboxPatch((x, y), width, height,
                            boxstyle="round,pad=0.05",
                            edgecolor='black', facecolor=color, linewidth=1.5)
        ax.add_patch(box)

        # Class name (bold, centered)
        ax.text(x + width/2, y + height - 0.15, name,
               ha='center', va='top', fontsize=10, fontweight='bold')

        # Separator line after name
        ax.plot([x + 0.05, x + width - 0.05],
               [y + height - 0.35, y + height - 0.35],
               'k-', linewidth=1)

        # Attributes
        attr_y = y + height - 0.45
        for attr in attributes:
            ax.text(x + 0.1, attr_y, attr, ha='left', va='top', fontsize=7)
            attr_y -= 0.15

        # Separator line before methods
        if methods:
            ax.plot([x + 0.05, x + width - 0.05],
                   [attr_y, attr_y], 'k-', linewidth=1)
            attr_y -= 0.1

        # Methods
        for method in methods:
            ax.text(x + 0.1, attr_y, method, ha='left', va='top', fontsize=7)
            attr_y -= 0.15

    # Draw SFML base class
    draw_class(7.5, 11.5, 3, 0.8, '<<sf::Drawable>>',
              [], ['+draw()'], 'lightyellow')

    # Draw Entity base class
    draw_class(7, 9, 4, 2.2, 'Entity (Abstract)',
              ['# texture: Texture', '# sprite: Sprite', '# position: Vector2f',
               '# isAlive: bool', '# isFriendly: bool'],
              ['+moveLeft()', '+moveRight()', '+getPosition()',
               '+update()', '+draw()', '+dead()', '+isKillable()'],
              'lightgreen')

    # Draw Mario class
    draw_class(0.5, 6, 3, 1.8, 'Mario',
              ['- bigMario: bool', '- canJump: bool', '- velocityX: float'],
              ['+update(int)', '+isBig()', '+setBigMario()',
               '+fallDown()', '+killingMove()'],
              'lightcoral')

    # Draw Enemy classes
    draw_class(4, 6, 2, 1.2, 'Turtle',
              ['+ position'],
              ['+update()'],
              'lightsalmon')

    draw_class(6.5, 6, 2, 1.2, 'Spikey',
              ['+ position'],
              ['+update()'],
              'lightsalmon')

    draw_class(9, 6, 2, 1.2, 'Plant1',
              ['+ position'],
              ['+update()'],
              'lightsalmon')

    draw_class(11.5, 6, 2, 1.2, 'Plant2',
              ['+ position'],
              ['+update()'],
              'lightsalmon')

    draw_class(14, 6, 2, 1.2, 'FlyTur',
              ['+ position'],
              ['+update()'],
              'lightsalmon')

    # Draw Bonus class
    draw_class(16.5, 6, 1.8, 1.2, 'Bonus',
              ['+ position'],
              ['+update()'],
              'lightgoldenrodyellow')

    # Draw TileMap class
    draw_class(0.5, 3.5, 3.5, 1.8, 'TileMap',
              ['- vertices: VertexArray', '- tileset: Texture', '- tileArray: int**'],
              ['+load(string)', '+draw()', '+collision()', '+getMapWidth()'],
              'lightsteelblue')

    # Draw Game class
    draw_class(4.5, 3.2, 4, 2.2, 'Game',
              ['- window: RenderWindow*', '- mario: Mario*', '- map: TileMap*',
               '- menu: Menu*', '- enemies: vector<Entity*>'],
              ['+run()', '- update()', '- render()', '- intersection()',
               '- addMobs()', '- drawMobs()'],
              'plum')

    # Draw Menu class
    draw_class(9, 3.5, 3, 1.8, 'Menu',
              ['- font: Font', '- menuItems: Text[]', '- selectedItem: int'],
              ['+draw()', '+MoveUp()', '+MoveDown()', '+gameWon()'],
              'lightcyan')

    # Draw GameInfo class
    draw_class(12.5, 3.5, 3.5, 1.8, 'GameInfo',
              ['- scoreText: Text', '- coins: int', '- lives: int'],
              ['+draw()', '+countTime()', '+increaseCoins()', '+getLife()'],
              'lightcyan')

    # Draw Screenshot utility
    draw_class(16.5, 4, 1.8, 0.8, 'Screenshot',
              [],
              ['+create()', '+removeSpace()'],
              'lavender')

    # Draw inheritance arrows (hollow triangle)
    def draw_inheritance(x1, y1, x2, y2):
        arrow = FancyArrowPatch((x1, y1), (x2, y2),
                               arrowstyle='-|>',
                               mutation_scale=20,
                               linewidth=1.5,
                               color='black',
                               linestyle='solid')
        ax.add_patch(arrow)

    # SFML to Entity
    draw_inheritance(9, 11.5, 9, 11.2)

    # Entity to all subclasses
    # Mario
    draw_inheritance(2, 7.8, 7.5, 9)
    # Turtle
    draw_inheritance(5, 7.2, 8, 9)
    # Spikey
    draw_inheritance(7.5, 7.2, 8.5, 9)
    # Plant1
    draw_inheritance(10, 7.2, 9, 9)
    # Plant2
    draw_inheritance(12.5, 7.2, 9.5, 9)
    # FlyTur
    draw_inheritance(15, 7.2, 10, 9)
    # Bonus
    draw_inheritance(17.4, 7.2, 10.5, 9)

    # Draw composition/association arrows
    def draw_composition(x1, y1, x2, y2, label=''):
        arrow = FancyArrowPatch((x1, y1), (x2, y2),
                               arrowstyle='->',
                               mutation_scale=15,
                               linewidth=1.2,
                               color='blue',
                               linestyle='solid')
        ax.add_patch(arrow)
        if label:
            mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(mid_x, mid_y + 0.1, label, ha='center', fontsize=7, color='blue')

    # Game to Mario
    draw_composition(6, 4.3, 2.5, 6, 'manages')
    # Game to TileMap
    draw_composition(4.5, 4, 3.5, 4.5, 'uses')
    # Game to Menu
    draw_composition(8.5, 4.3, 9, 4.5, 'uses')
    # Game to GameInfo
    draw_composition(8.5, 4.5, 12.5, 4.5, 'uses')

    plt.tight_layout()
    plt.savefig('/home/user/SuperMario/docs/class_diagram.png', dpi=300, bbox_inches='tight')
    print("✓ Class diagram saved as class_diagram.png")
    plt.close()


def create_sequence_diagram():
    """Create UML Sequence Diagram"""
    fig, ax = plt.subplots(figsize=(16, 12))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 12)
    ax.axis('off')

    # Title
    ax.text(8, 11.5, 'SuperMario Game - Main Game Flow Sequence Diagram',
            ha='center', va='top', fontsize=16, fontweight='bold')

    # Define participants
    participants = [
        ('Player', 0.8),
        ('Game', 2.5),
        ('Menu', 4.5),
        ('Mario', 6.5),
        ('TileMap', 8.5),
        ('Enemy', 10.5),
        ('Bonus', 12.5),
        ('GameInfo', 14.5)
    ]

    # Draw participant boxes
    for name, x in participants:
        rect = FancyBboxPatch((x-0.5, 10.5), 1, 0.5,
                             boxstyle="round,pad=0.05",
                             edgecolor='black', facecolor='lightblue', linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x, 10.75, name, ha='center', va='center', fontsize=9, fontweight='bold')

        # Draw lifelines
        ax.plot([x, x], [10.5, 0.5], 'k--', linewidth=0.8, alpha=0.5)

    # Helper function to draw message arrows
    def draw_message(from_x, to_x, y, label, style='->'):
        if style == '->':
            arrow = FancyArrowPatch((from_x, y), (to_x, y),
                                   arrowstyle='->',
                                   mutation_scale=15,
                                   linewidth=1.2,
                                   color='black')
        else:  # return message
            arrow = FancyArrowPatch((from_x, y), (to_x, y),
                                   arrowstyle='->',
                                   mutation_scale=15,
                                   linewidth=1.0,
                                   color='black',
                                   linestyle='dashed')
        ax.add_patch(arrow)

        # Label
        mid_x = (from_x + to_x) / 2
        ax.text(mid_x, y + 0.1, label, ha='center', fontsize=7,
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='none'))

    # Helper to draw activation box
    def draw_activation(x, y_start, y_end):
        rect = patches.Rectangle((x-0.1, y_end), 0.2, y_start-y_end,
                                linewidth=1, edgecolor='black', facecolor='lightgray')
        ax.add_patch(rect)

    # Draw sequence flow
    y = 10.0

    # Section: Initialization
    ax.text(0.2, y, '== Game Initialization ==', fontsize=9, fontweight='bold', style='italic')
    y -= 0.4

    draw_message(0.8, 2.5, y, 'Start Application')
    y -= 0.3
    draw_message(2.5, 4.5, y, 'new Menu()')
    y -= 0.3
    draw_message(2.5, 8.5, y, 'new TileMap()')
    y -= 0.3
    draw_message(2.5, 8.5, y, 'load("array.txt")')
    y -= 0.3
    draw_message(2.5, 6.5, y, 'new Mario()')
    y -= 0.3
    draw_message(2.5, 14.5, y, 'new GameInfo()')
    y -= 0.3
    draw_message(2.5, 10.5, y, 'create enemies')
    y -= 0.5

    # Section: Main Menu
    ax.text(0.2, y, '== Main Menu ==', fontsize=9, fontweight='bold', style='italic')
    y -= 0.4
    draw_message(2.5, 4.5, y, 'draw(window)')
    y -= 0.3
    draw_message(4.5, 0.8, y, 'Display Menu', '-->')
    y -= 0.3
    draw_message(0.8, 4.5, y, 'Select "Start"')
    y -= 0.3
    draw_message(4.5, 2.5, y, 'state=PLAY', '-->')
    y -= 0.5

    # Section: Game Loop
    ax.text(0.2, y, '== Game Loop ==', fontsize=9, fontweight='bold', style='italic')
    y -= 0.4

    # Input
    draw_message(0.8, 2.5, y, 'Keyboard Input')
    y -= 0.3
    draw_message(2.5, 6.5, y, 'moveLeft/Right()')
    y -= 0.4

    # Update
    draw_message(2.5, 6.5, y, 'update()')
    draw_activation(6.5, y, y - 0.3)
    y -= 0.3
    draw_message(2.5, 10.5, y, 'update() [enemies]')
    y -= 0.4

    # Collision
    draw_message(2.5, 8.5, y, 'collision(Mario)')
    y -= 0.3
    draw_message(2.5, 2.5, y, 'intersection(Mario, Enemy)')
    draw_activation(2.5, y, y - 0.6)
    y -= 0.3
    draw_message(2.5, 6.5, y, 'killingMove()')
    y -= 0.3
    draw_message(2.5, 14.5, y, 'increaseScore()')
    y -= 0.4

    # Bonus collection
    draw_message(2.5, 12.5, y, 'check bonus collision')
    y -= 0.3
    draw_message(2.5, 14.5, y, 'increaseCoins()')
    y -= 0.4

    # Render
    draw_message(2.5, 8.5, y, 'draw(window)')
    y -= 0.3
    draw_message(2.5, 10.5, y, 'draw(window) [enemies]')
    y -= 0.3
    draw_message(2.5, 6.5, y, 'draw(window)')
    y -= 0.3
    draw_message(2.5, 14.5, y, 'draw(window)')
    y -= 0.3
    draw_message(14.5, 0.8, y, 'Display HUD', '-->')
    y -= 0.5

    # Win condition
    ax.text(0.2, y, '== Win / Game Over ==', fontsize=9, fontweight='bold', style='italic')
    y -= 0.4
    draw_message(2.5, 4.5, y, 'gameWon()')
    y -= 0.3
    draw_message(4.5, 0.8, y, 'Display Victory', '-->')

    plt.tight_layout()
    plt.savefig('/home/user/SuperMario/docs/sequence_diagram.png', dpi=300, bbox_inches='tight')
    print("✓ Sequence diagram saved as sequence_diagram.png")
    plt.close()


if __name__ == '__main__':
    print("Generating UML diagrams with matplotlib...")
    print("-" * 50)
    create_class_diagram()
    create_sequence_diagram()
    print("-" * 50)
    print("All diagrams generated successfully!")
