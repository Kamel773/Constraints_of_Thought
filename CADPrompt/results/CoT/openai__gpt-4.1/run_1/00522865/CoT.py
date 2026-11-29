import cadquery as cq

# Step 1: Create the rectangular base
base_length = 1.5
base_width = 1.2
base_height = 0.147638

base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Cut out the central rectangular hollow
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811

# The hollow starts at the top surface, cuts downwards
base = (
    base.faces(">Z").workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .rect(hollow_length, hollow_width)
    .cutBlind(-hollow_depth)
)

# Step 3: Add the second rectangle on top, centered
second_rect_length = 1.25274
second_rect_width = 0.982742
second_rect_height = 0.041339

# The second rectangle's bottom sits on the base's top
second_rect = (
    cq.Workplane("XY")
    .box(second_rect_length, second_rect_width, second_rect_height)
    .translate((0, 0, base_height/2 + second_rect_height/2))
)

# Step 4: Add the third rectangle on top of the second
third_rect_length = 0.059055
third_rect_width = 0.11811
third_rect_height = 0.088583

# Offset from the end (X) and side (Y) of the second rectangle
x_offset = (second_rect_length/2) - 0.390573 - (third_rect_length/2)
y_offset = (second_rect_width/2) - 0.314204 - (third_rect_width/2)

third_rect = (
    cq.Workplane("XY")
    .box(third_rect_length, third_rect_width, third_rect_height)
    .translate((x_offset, y_offset, base_height + second_rect_height + third_rect_height/2))
)

# Step 5: Mirror the third rectangle to the opposite side (Y axis)
third_rect_mirror = third_rect.mirror(mirrorPlane="YZ")

# Step 6: Combine all parts
assembly = base.union(second_rect).union(third_rect).union(third_rect_mirror)

# Step 7: Translate the assembly so the base is centered vertically at its half height
# (i.e., move entire assembly so base bottom is at z=0, base center at z=base_height/2)
# The base is already centered at z=0, so no translation needed if constructed as above.

# Export
assembly.val().exportStl("CoT.stl")
