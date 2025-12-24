#!/usr/bin/env python3
"""
Generate UML diagrams from PlantUML files using online PlantUML server
"""

import os
from plantuml import PlantUML

def generate_diagrams():
    """Generate PNG images from PlantUML files"""

    # Initialize PlantUML with online server
    plantuml = PlantUML(url='http://www.plantuml.com/plantuml/img/')

    # Define input and output files
    diagrams = [
        {
            'input': 'class_diagram.puml',
            'output': 'class_diagram.png',
            'name': 'Class Diagram'
        },
        {
            'input': 'sequence_diagram.puml',
            'output': 'sequence_diagram.png',
            'name': 'Sequence Diagram'
        }
    ]

    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))

    print("Generating UML diagrams...")
    print("-" * 50)

    for diagram in diagrams:
        input_file = os.path.join(script_dir, diagram['input'])
        output_file = os.path.join(script_dir, diagram['output'])

        try:
            # Read the PlantUML source
            with open(input_file, 'r', encoding='utf-8') as f:
                plantuml_code = f.read()

            print(f"Processing {diagram['name']}...")
            print(f"  Input: {diagram['input']}")

            # Generate PNG from PlantUML code
            plantuml.processes_file(input_file, outfile=output_file)

            print(f"  Output: {diagram['output']}")
            print(f"  ✓ {diagram['name']} generated successfully")
            print()

        except Exception as e:
            print(f"  ✗ Error generating {diagram['name']}: {str(e)}")
            print()

    print("-" * 50)
    print("Diagram generation complete!")

if __name__ == '__main__':
    generate_diagrams()
