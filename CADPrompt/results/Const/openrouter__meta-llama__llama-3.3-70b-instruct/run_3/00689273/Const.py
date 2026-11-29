from cadquery import cq

# Step 1: Create a short, wide cylinder for the whistle base
whistle_base = cq.Workplane("XY").circle(0.651607 / 2).extrude(0.325804)

# Step 2: Define the dimensions of the rectangular block
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006

# Step 3: Position the rectangular block on the cylinder's curved surface
block = (cq.Workplane("XY")
           .rect(block_width, block_length)
           .extrude(block_height)
           .translate([(0.651607 / 2) - (block_width / 2), 0, (0.325804 + 0.05)])
           )

# Step 4: Extrude the rectangular block outwards from the cylinder
extruded_block = block

# Step 5: Combine the cylinder and the extruded block to form the whistle object
whistle_object = whistle_base.union(extruded_block)

# Export the whistle object as an STL file
whistle_object.val().exportStl("Const.stl")