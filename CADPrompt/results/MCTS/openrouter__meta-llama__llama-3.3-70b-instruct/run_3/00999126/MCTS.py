from cadquery import cq

# Step 1: Sketch a base rectangle
rect = cq.Workplane("XY").rect(1.48234, 0.413495)

# Step 2: Add two rectangular cutouts to the base sketch
left_cutout = cq.Workplane("XY").rect(0.320737, 0.187173).translate(((-0.5 * 1.48234 + 0.101171), (-0.5 * 0.413495))).extrude(0.039009)
right_cutout = cq.Workplane("XY").rect(0.147465, 0.183609).translate(((0.5 * 1.48234 - 0.115044 - 0.147465), (-0.5 * 0.413495))).extrude(0.039009)
combined_cutouts = left_cutout.union(right_cutout)
base_sketch = rect.extrude(0.039009).cut(combined_cutouts)

# Step 3: Extrude the modified sketch with cutouts to a height of 0.039009 units
result = base_sketch

# Step 4: Translate the resulting 3D object by 0.008832 units in the X-axis and adjust its vertical position by translating it half the height upwards
final_result = result.translate((0.008832, 0, 0.5 * 0.039009))

# Save the output as an STL file
final_result.val().exportStl("MCTS.stl")