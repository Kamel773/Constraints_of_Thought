from cadquery import cq

def create_model():
    # Step 1: Sketch a rectangle with dimensions 0.47368 units in length and 0.31579 units in width as the base of the block.
    rect = cq.Workplane("XY").rect(0.47368, 0.31579)
    
    # Step 2: Extrude the sketched rectangle to a height of 0.75 units to create the rectangular block.
    block = rect.extrude(0.75)
    
    # Step 3: Position a cylinder with a diameter of 0.196206 units above the midpoint of the rectangle, with its top 0.146132 units below the top surface of the rectangle, and then negatively extrude it through the block to create a circular hole.
    cylinder = cq.Workplane("XY").circle(0.196206/2).extrude(-0.75)
    cylinder = cylinder.translate((0.47368/2, 0.31579/2, 0.75 - 0.146132))
    block = block.cut(cylinder)
    
    # Step 4: Sketch a thin rectangle with a width of 0.007895 units, aligned with the edge of the block and the center of the circular hole, then extrude it through the block from the top surface down to a depth of 0.196132 units to create the slit.
    slit = cq.Workplane("XY").rect(0.007895, 0.31579).extrude(-0.196132)
    slit = slit.translate((0.47368/2, 0.31579/2, 0.75 - 0.146132))
    block = block.cut(slit)
    
    return block

def main():
    model = create_model()
    # Save the output with .val().exportStl("MCTS.stl")
    model.val().exportStl("MCTS.stl")

if __name__ == '__main__':
    main()