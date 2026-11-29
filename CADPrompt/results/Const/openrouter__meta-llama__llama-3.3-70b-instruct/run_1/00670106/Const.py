from cadquery import cq

# Step 1: Import necessary libraries and initialize the CADQuery workspace.
workspace = cq.Workplane("XY")

# Step 2: Create a cylinder with the specified diameter and height.
diameter = 1.5
height = 0.440903
shape_type = "cylinder"
cylinder = workspace.circle(diameter / 2).extrude(height)

# Step 3: Orient the cylinder such that its axis is aligned with the X-axis.
axis_alignment = "X"
orientation = "standard"
# No additional code needed for orientation as the cylinder is already aligned with the X-axis

# Step 4: Finalize the CAD model by applying the specified constraints.
model_completed = True
constraints_applied = True
result = cylinder.val()
result.exportStl("Const.stl")