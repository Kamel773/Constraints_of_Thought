from cadquery import cq

def create_block():
    # Create a new CADQuery assembly
    block = (cq.Workplane("XY")
               .rect(0.75, 0.1875)
               .extrude(0.00391)
               # Create a circular hole in the center of the rectangle
               .faces("+Z")
               .hole(0.12512 / 2))
    return block

# Create the block and export it to an STL file
block = create_block()
result = block.val().exportStl("ToT.stl")