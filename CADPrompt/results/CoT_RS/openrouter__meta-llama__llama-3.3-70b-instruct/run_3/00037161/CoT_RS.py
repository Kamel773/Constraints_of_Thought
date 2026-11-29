from cadquery import cq

def create_square_with_hole():
    # Create a square with dimensions 1.5 units in length and width, and 0.0255 units in height
    square = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.0255)
    # Create a smaller empty rectangle in the center of the square, with dimensions 0.12 units in length and 0.24 units in width, and the same height as the square
    hole = cq.Workplane("XY").rect(0.12, 0.24).extrude(0.0255)
    # Subtract the hole from the square to create the desired shape
    result = square - hole
    return result

def main():
    result = create_square_with_hole()
    save_path = "CoT_RS.stl"
    result.val().exportStl(save_path)
if __name__ == '__main__':
    main()