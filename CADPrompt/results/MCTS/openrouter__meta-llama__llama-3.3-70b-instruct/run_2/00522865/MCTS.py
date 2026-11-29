from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 1.2 units in width to serve as the base of the model.
base = cq.Workplane("XY").rect(1.5, 1.2)

# Step 2: Extrude the base sketch to a height of 0.147638 units to create the rectangular base.
base = base.extrude(0.147638)

# Step 3: Cut out a rectangular hollow from the center of the base with dimensions 0.975 units in length, 0.675 units in width, and 0.11811 units in depth.
hollow = cq.Workplane("XY").rect(0.975, 0.675).extrude(0.11811)
base = base.cut(hollow)

# Step 4: On top of the base, centered, add a second rectangle that is 1.25274 units in length, 0.982742 units in width, and 0.041339 units in height.
second_rect = cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second_rect)

# Step 5: On top of the second rectangle, at its center, place a third rectangle that is 0.059055 units in length, 0.11811 units in width, and 0.088583 units in height.
third_rect = cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583)
base = base.union(third_rect.translate((0.390573, 0.314204, 0.041339)))

# Step 6: Mirror the third rectangle on the opposite side of the second rectangle, maintaining the same distances from the edges.
base = base.union(third_rect.mirror("XY").translate((0.390573, -0.314204, 0.041339)))

# Step 7: Translate the entire assembly so that the base is centered vertically at its half height.
base = base.translate((0, 0, -0.073819))

# Export the model as an STL file
result = base.val()
result.exportStl("MCTS.stl")