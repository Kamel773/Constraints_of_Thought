import cadquery as cq

# Step 1: Create the outer cylinder (tube shell)
outer_diameter = 0.75
inner_diameter = 0.3125
height = 1.5

outer_cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# Step 2: Hollow out the cylinder
hollow_cylinder = (
    outer_cylinder
    .faces("<Z")  # Start sketching on the bottom face
    .workplane()
    .circle(inner_diameter / 2)
    .extrude(height, combine=False)
)

hollow_tube = outer_cylinder.cut(hollow_cylinder)

# Step 3: Rotate to orient horizontally (axis aligned to X)
hollow_tube = hollow_tube.rotate((0, 0, 0), (0, 1, 0), 90)

# Export as STL
hollow_tube.val().exportStl("Const.stl")