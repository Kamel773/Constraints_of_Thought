import cadquery as cq

# Parameters
outer_diameter = 0.75
inner_diameter = 0.3125
height = 1.5

# Step 1: Create the outer cylinder (vertical by default)
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Hollow out the cylinder by subtracting the inner cylinder
hollow_cyl = outer_cyl.faces('>Z').workplane().circle(inner_diameter / 2).cutThruAll()

# Step 3: Rotate the cylinder 90 degrees around X to make it horizontal
horizontal_cyl = hollow_cyl.rotate((0, 0, 0), (1, 0, 0), 90)

# Step 4: Export to STL
horizontal_cyl.val().exportStl("CoT_RS.stl")