from cadquery import cq

# Create a new CadQuery assembly
pipe = cq.Workplane('XY')

# Define the inner and outer circle parameters
inner_diameter = 0.70248  # inches
outer_diameter = 0.825  # inches
height = 0.75  # inches
flange_height = 0.01125  # inches

# Create the inner circle extrusion
inner_circle = pipe.circle(inner_diameter / 2).extrude(height)

# Create the outer circle extrusion for the flange
outer_circle = pipe.circle(outer_diameter / 2).extrude(flange_height)

# Combine the inner circle and outer circle extrusions using boolean operations
pipe = (cq.Workplane('XY')
       .add(inner_circle)
       .add(outer_circle)
       )

# Save the result as an STL file
result = pipe.val().exportStl('CoT.stl')