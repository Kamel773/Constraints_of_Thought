from cadquery import cq

# Step 1: Create an isosceles trapezium sketch with specified dimensions
base_length = 0.3
Top_length =0.225
height = 0.1875
trapezium = cq.Sketch()
trapezium.segment((0, height/2), (base_length/2, height/2))
trapezium.segment((base_length/2, height/2), (Top_length/2 + (base_length - Top_length)/2, -height/2))
trapezium.segment((Top_length/2 + (base_length - Top_length)/2, -height/2), (-Top_length/2 - (base_length - Top_length)/2, -height/2))
trapezium.segment((-Top_length/2 - (base_length - Top_length)/2, -height/2), (-base_length/2, height/2))
trapezium.segment((-base_length/2, height/2), (0, height/2))

# Step 2: Center the trapezium sketch
# No explicit centering needed as the sketch is already centered

# Step 3: Extrude the trapezium sketch to form a prism
extrusion_length = 0.75
prism = trapezium.val().extrude({'offset': [0,0,extrusion_length]})

# Step 4: Ensure correct orientation of the prism
# No explicit orientation needed as the extrusion is already along the z-axis

# Export the solid object as an STL file
prism.val().exportStl("Const.stl")