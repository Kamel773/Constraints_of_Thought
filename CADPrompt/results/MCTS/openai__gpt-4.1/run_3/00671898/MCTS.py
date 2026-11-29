import cadquery as cq

# Parameters
base_total_length = 0.676776  # total length of base
base_y = 0.0                  # y coordinate of base
base_width = 0.20312          # not used for profile, for reference
extrude_depth = 0.75          # extrusion depth
translate_x = -0.349931       # translation along x

# Peaks and troughs (x, y)
# We need to assemble the sequence of points along the base, with their heights (y-coordinates)
# Let's deduce the x positions for the peaks and troughs, assuming a left-to-right tracing of the base
#
# Given: the three mountains are connected, their bases are contiguous, and the heights at each peak/trough are given as y-coordinates.
# We'll assign the following point sequence (from left to right):
#
# 0: (0, 0)              # start of base
# 1: (A, peak1_y)        # first peak
# 2: (B, trough1_y)      # trough between 1st and 2nd
# 3: (C, peak2_y)        # center peak
# 4: (D, trough2_y)      # trough between 2nd and 3rd
# 5: (E, peak3_y)        # third peak
# 6: (base_total_length, 0) # end of base

# We'll evenly distribute the x-positions between the features, since only the y's are specified and base is continuous.
# Let's define the x positions:
num_segments = 6 # number of segments between 7 points
segment_length = base_total_length / num_segments

# Heights from prompt
peak1_y = 0.102138
trough1_y = 0.059507
peak2_y = 0.135891
trough2_y = 0.05773
peak3_y = 0.089704

# Build points list
points = [
    (0, 0),
    (segment_length, peak1_y),
    (2*segment_length, trough1_y),
    (3*segment_length, peak2_y),
    (4*segment_length, trough2_y),
    (5*segment_length, peak3_y),
    (base_total_length, 0)
]

# 1. Sketch the front profile by drawing three connected triangles based on the specified peak and trough coordinates and the total base length.
profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# 2. Extrude the mountain profile sketch by 0.75 units to create the 3D object.
mountain = profile.extrude(extrude_depth)

# 3. Translate the extruded 3D mountain object along the x-axis by -0.349931 units.
mountain = mountain.translate((translate_x, 0, 0))

# Export to STL
mountain.val().exportStl("MCTS.stl")