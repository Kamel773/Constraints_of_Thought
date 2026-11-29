import cadquery as cq

# 1. Create the base
base_length = 1.5
base_width = 1.2
base_height = 0.147638

base = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# 2. Cut the centered hollow from the base
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811

hollow = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(hollow_length, hollow_width)
    .extrude(-hollow_depth)
)

model = base.cut(hollow)

# 3. Add the second rectangle on top of the base, centered
second_length = 1.25274
second_width = 0.982742
second_height = 0.041339

second_z = base_height  # Place on top of the base
second = (
    cq.Workplane('XY')
    .workplane(offset=second_z)
    .center(0, 0)
    .rect(second_length, second_width)
    .extrude(second_height)
)

model = model.union(second)

# 4. Add the third rectangle on top of the second rectangle, positioned as specified
third_length = 0.059055
third_width = 0.11811
third_height = 0.088583

# 5. Mirror the third rectangle on the opposite side
# The third rectangle is to be placed on the top face of the second rectangle,
# positioned 0.390573 units from the end and 0.314204 units from the side of the second rectangle

# Calculate positions relative to the center of the second rectangle
# X offset: from end, so along X axis
# Y offset: from side, so along Y axis
x_offset = (second_length / 2) - 0.390573 - (third_length / 2)
y_offset = (second_width / 2) - 0.314204 - (third_width / 2)

third_z = base_height + second_height  # On top of the second rectangle

# First third rectangle (positive offsets)
third1 = (
    cq.Workplane('XY')
    .workplane(offset=third_z)
    .center(x_offset, y_offset)
    .rect(third_length, third_width)
    .extrude(third_height)
)

# Second third rectangle (mirror across both axes)
third2 = (
    cq.Workplane('XY')
    .workplane(offset=third_z)
    .center(-x_offset, -y_offset)
    .rect(third_length, third_width)
    .extrude(third_height)
)

model = model.union(third1).union(third2)

# 6. Translate the entire assembly so that the base is centered vertically at its half height
# The base was built at Z=0 (bottom at Z=0), so we need to shift everything up by base_height/2
model = model.translate((0, 0, base_height / 2))

# Export as STL
model.val().exportStl("MCTS.stl")