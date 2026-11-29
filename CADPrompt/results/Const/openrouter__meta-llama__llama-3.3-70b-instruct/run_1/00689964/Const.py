from cadquery import cq

# Step 1: Create a sketch of a regular hexagon for the screw head
hexagon = cq.Workplane("XY").polygon(6, 0.61859)

# Step 2: Extrude the hexagonal sketch to form the screw head
screw_head = hexagon.extrude(0.214286)

# Step 3: Draw a smaller circle inside the hexagon for the bolt
bolt = cq.Workplane("XY").circle(0.321427 / 2).extrude(0.75025)

# Step 4: Extrude the circular sketch outward to form the bolt
# No additional code needed, already extruded in step 3

# Step 5: Combine the extruded hexagon and circle to form the screw
screw = screw_head.union(bolt)

# Export the screw as an STL file
screw.val().exportStl("Const.stl")