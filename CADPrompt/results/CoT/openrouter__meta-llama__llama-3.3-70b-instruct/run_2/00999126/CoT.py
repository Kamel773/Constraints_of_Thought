from cadquery import cq

# Create the base rectangle
base_rect = (cq.Workplane("XY")
              .rect(1.48234, 0.413495)
              .extrude(0.039009))

# Create the right cutout
right_cutout = (cq.Workplane("XY")
                .rect(0.147465, 0.183609)
                .translate((1.48234 - 0.147465 - 0.115044, 0))
                .extrude(0.039009))

# Create the left cutout
left_cutout = (cq.Workplane("XY")
               .rect(0.320737, 0.187173)
               .translate((-0.101171, 0))
               .extrude(0.039009))

# Subtract the cutouts from the base rectangle
obj = base_rect - right_cutout - left_cutout

# Adjust the entire object slightly in the X-axis and center it vertically
obj = obj.translate((0.008832, 0, 0.039009 / 2))

# Export the object to an STL file
obj.val().exportStl("CoT.stl")