from cadquery import cq

# Step 1: Create a base plate with the specified base width
base_width = 0.767871
base = cq.Workplane("XY").rect(base_width, 1).extrude(0.1)

# Step 2: Create a top plate with the specified top width
top_width = 1.04978
top = cq.Workplane("XY").rect(top_width, 1).extrude(0.1)

# Step 3: Extrude the base and top plates to the specified height
height = 0.576632
base = base.faces("<Z").workplane().rect(base_width, 1).extrude(height)
top = top.faces("<Z").workplane().rect(top_width, 1).extrude(height)

# Step 4: Create an isosceles trapezoid by lofting the base and top plates
trapezoid = (cq.Workplane("XY")
   .moveTo(-base_width/2, 0)
   .lineTo(base_width/2, 0)
   .lineTo(top_width/2, height)
   .lineTo(-top_width/2, height)
   .close()
)

base_face = base.faces("<Z").val()
top_face = top.faces("<Z").val()

trapezoid_loft = trapezoid.loft([base_face, top_face])

# Step 5: Center the trapezoid
center_x = (base_width + top_width) / 4
trapezoid_loft = trapezoid_loft.translate((-center_x, 0, -height/2))

# Step 6: Rotate the trapezoid for proper orientation
trapezoid_loft = trapezoid_loft.rotate((0, 0, 0), (0, 0, 1), 0)

# Step 7: Apply translation adjustments to the trapezoid
translation_x = 0.012814 / 2
trapezoid_loft = trapezoid_loft.translate((translation_x, 0, 0))

# Export the trapezoid as an STL file
trapezoid_loft.val().exportStl("Const.stl")