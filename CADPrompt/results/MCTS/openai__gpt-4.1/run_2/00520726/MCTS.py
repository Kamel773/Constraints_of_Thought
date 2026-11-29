import cadquery as cq

# Parameters
block_length = 0.5
block_width = 0.5
block_height = 0.633333
cyl_diameter = 0.316667
cyl_height = 0.116667
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
recess = 0.05

# 1. Create base block
model = cq.Workplane("XY").box(block_length, block_width, block_height, centered=(True, True, False))

# 2. Add cylinder on top, centered
model = model.faces("+Z").workplane(centerOption="CenterOfMass").circle(cyl_diameter/2).extrude(cyl_height)

# 3. Cut cavity from bottom, leaving a 0.05 unit thickness
# The cavity starts at z = recess above the bottom face
cavity_z_start = recess
cavity = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=cavity_z_start)
    .rect(cavity_length, cavity_width, centered=True)
    .extrude(cavity_depth)
)
model = model.cut(cavity)

# 4. Export as STL
model.val().exportStl("MCTS.stl")