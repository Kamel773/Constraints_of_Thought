from cadquery import cq

# Step 1: Import the necessary CADQuery library and initialize the workspace.
import cadquery as cq

# Step 2: Create a cylinder with the specified diameter and height.
d = 1.5  # diameter
h = 0.440903  # height
cylinder = cq.Workplane("XY").circle(d / 2).extrude(h)

# Step 3: Orient the cylinder such that its axis is aligned with the X-axis.
# Since we are using the X-axis as the extrusion direction, no further orientation is needed.

# Step 4: Generate the CAD object using the defined constraints.
cad_object = cylinder

cad_object.val().exportStl("Const.stl")