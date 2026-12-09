import xtrack as xt
import xpart as xp
import numpy as np

'''
Whole-element FCC-ee Damping Ring (DR)

Xsuite translation of the MAD-X model circringwgl.seq from https://gitlab.cern.ch/acc-models/fcc/acc-models-fcc-ee-inj-dr

Ring build:
The DR has 6 arcs of FODO cells with 2 families of dispersion (up and downstream of arcs)
and six straight sections inbetween them:
3 wiggler straights, 1 RF straight and 2 injection straights.
Thr first injection straight is split by s = 0. (around an s point in the drift)

Lattice build:
In the MAD-X version, every quad is split into 2 halves and every sext into
4 slices. Here they are whole elements; the variable names of the .seq MAD-X
file are kept however.

The wiggler pole modelling is defined with k0 (preserves ref orbit)
with the the MAD-X definition (with magnet entrance/exit angle) lets commented out.
'''

#########################################
# fcc-ee dr beam definition #
#########################################
particle = "positron"
energy0_gev = 2.86

particle_ref = xp.Particles(
    mass0=xp.ELECTRON_MASS_EV,
    q0=+1,
    energy0=energy0_gev * 1e9
)


#########################################
# xsuite fcc-ee dr #
#########################################
env = xt.get_environment()
env.particle_ref = particle_ref
env.vars.default_to_zero = False

env["pi"] = np.pi

#########################################
# rigidity
#########################################
env.vars.update({
    "narc": 6,           # number of arcs
    "nfodo": 18,         # number of fodo cells per arc
    "nwgl_straight": 3,  # number of wiggler straights
    "e0": 2.86,          # energy [GeV]
    "bw": 1.9,           # wiggler peak field [T]
})

env["brho"] = "e0/0.2998"   # magnetic rigidity [T m]

#########################################
# straight-section start/end quad (sfdq1)
#########################################
env["lqfd"] = 0.23  # madx whole quad length
env["lsfdq1"] = "2*(lqfd/2.)"
env["ksfdq1"] = 3.02302888652768

# Maps are linear so num kicks wont affect the optics (every map sol is exact)
env.new("sfdq1", xt.Quadrupole, length="lsfdq1", k1="ksfdq1")


#########################################
# injection straight elements
#########################################
env["lqinje"] = 0.1 * 2 # whole elements are double the length

env.vars.update({
    "kqinje9":  2.16171819648382,
    "kqinje8":  0.293461985520101,
    "kqinje7": -2.31674195347116,
    "kqinje6": -0.366265687484111,
    "kqinje5": -0.818153576944532,
    "kqinje4": -1.17926896535114,
    "kqinje3":  2.14819559367889,
    "kqinje2":  1.65011685729998,
    "kqinje1": -3.29104755869609,
    "kqinje12": 0,
    "kqinje11": -0.86819593516386,
})

env.new("qinje9",  xt.Quadrupole, length="lqinje", k1="kqinje9")
env.new("qinje8",  xt.Quadrupole, length="lqinje", k1="kqinje8")
env.new("qinje7",  xt.Quadrupole, length="lqinje", k1="kqinje7")
env.new("qinje6",  xt.Quadrupole, length="lqinje", k1="kqinje6")
env.new("qinje5",  xt.Quadrupole, length="lqinje", k1="kqinje5")
env.new("qinje4",  xt.Quadrupole, length="lqinje", k1="kqinje4")
env.new("qinje3",  xt.Quadrupole, length="lqinje", k1="kqinje3")
env.new("qinje2",  xt.Quadrupole, length="lqinje", k1="kqinje2")
env.new("qinje1",  xt.Quadrupole, length="lqinje", k1="kqinje1")
env.new("qinje12", xt.Quadrupole, length="lqinje", k1="kqinje12")
env.new("qinje11", xt.Quadrupole, length="lqinje", k1="kqinje11")

env.new("mkijc", xt.Marker)
env.new("mkrij", xt.Marker)

#########################################
# injection straight cells
#########################################
# injection straight 1 = inj_b (at s = 0) + ... + inj_a (at s_end)

# .seq: inj straight 1a (1st half), s = 367.045 -> 373.785
s0, s1 = 367.045, 373.785
env.new_line(
    name="inj_a",
    length=s1 - s0,
    components=[
        env.place(env.new("sfdq1.inj_a", "sfdq1"), anchor="center", at=(367.1025 + 367.2175)/2 - s0),
        env.place(env.new("qinje11.inj_a", "qinje11"), anchor="center", at=(367.5275 + 367.6275)/2 - s0),
        env.place(env.new("qinje12.inj_a", "qinje12"), anchor="center", at=(367.9275 + 368.0275)/2 - s0),
        env.place(env.new("qinje1.inj_a", "qinje1"), anchor="center", at=(368.33 + 368.43)/2 - s0),
        env.place(env.new("qinje2.inj_a", "qinje2"), anchor="center", at=(368.73 + 368.83)/2 - s0),
        env.place(env.new("qinje3.inj_a", "qinje3"), anchor="center", at=(369.13 + 369.23)/2 - s0),
        env.place(env.new("qinje4.inj_a", "qinje4"), anchor="center", at=(369.93 + 370.03)/2 - s0),
        env.place(env.new("qinje5.inj_a", "qinje5"), anchor="center", at=(370.33 + 370.43)/2 - s0),
        env.place(env.new("qinje6.inj_a", "qinje6"), anchor="center", at=(370.73 + 370.83)/2 - s0),
        env.place(env.new("qinje7.inj_a", "qinje7"), anchor="center", at=(371.53 + 371.63)/2 - s0),
        env.place(env.new("qinje8.inj_a", "qinje8"), anchor="center", at=(371.93 + 372.03)/2 - s0),
        env.place(env.new("qinje9.inj_a", "qinje9"), anchor="center", at=(372.33 + 372.43)/2 - s0),
        env.place(env.new("mkijc.inj_a", "mkijc"), at=372.48 - s0),
        env.place(env.new("mkrij.inj_a", "mkrij"), at=s1 - s0),
    ],
)

# .seq: inj straight 1b (2nd half), s = 0.0 -> 6.51
s0, s1 = 0.0, 6.51
env.new_line(
    name="inj_b",
    length=s1 - s0,
    components=[
        env.place(env.new("mkijc.inj_b", "mkijc"), at=1.305 - s0),
        env.place(env.new("qinje9.inj_b", "qinje9"), anchor="center", at=(1.355 + 1.455)/2 - s0),
        env.place(env.new("qinje8.inj_b", "qinje8"), anchor="center", at=(1.755 + 1.855)/2 - s0),
        env.place(env.new("qinje7.inj_b", "qinje7"), anchor="center", at=(2.155 + 2.255)/2 - s0),
        env.place(env.new("qinje6.inj_b", "qinje6"), anchor="center", at=(2.955 + 3.055)/2 - s0),
        env.place(env.new("qinje5.inj_b", "qinje5"), anchor="center", at=(3.355 + 3.455)/2 - s0),
        env.place(env.new("qinje4.inj_b", "qinje4"), anchor="center", at=(3.755 + 3.855)/2 - s0),
        env.place(env.new("qinje3.inj_b", "qinje3"), anchor="center", at=(4.555 + 4.655)/2 - s0),
        env.place(env.new("qinje2.inj_b", "qinje2"), anchor="center", at=(4.955 + 5.055)/2 - s0),
        env.place(env.new("qinje1.inj_b", "qinje1"), anchor="center", at=(5.355 + 5.455)/2 - s0),
        env.place(env.new("qinje12.inj_b", "qinje12"), anchor="center", at=(5.7575 + 5.8575)/2 - s0),
        env.place(env.new("qinje11.inj_b", "qinje11"), anchor="center", at=(6.1575 + 6.2575)/2 - s0),
    ],
)

#########################################
# dispersion suppressor elements
#########################################

# ---ds quads---
env["lqdsl"] = 0.24
env["lqds"] = 0.24
env["lqds7"] = "2*(lqdsl/2.)"
env["lqds6"] = "2*(lqdsl/2.)"
env["lqds5"] = "2*(lqds/2.)"
env["lqds4"] = "2*(lqds/2.)"
env["lqds3"] = "2*(lqds/2.)"
env["lqds2"] = "2*(lqds/2.)"
env["lqds1"] = "2*(lqds/2.)"

env.vars.update({
    "kqds7l": -5.31853648777235,   # ds_in knobs
    "kqds6l":  2.32520446528596,
    "kqds5l":  2.83990584927181,
    "kqds4l": -2.11946506433391,
    "kqds3l": -2.58625109511233,
    "kqds2l": -2.38228723733512,
    "kqds1l":  2.02940392146943,
    "kqds4r": -0.101590908276119,  # ds_out knobs
    "kqds1r": -0.168706521977443,
    "kqds2r": -0.608582106019856,
    "kqds3r": -3.30617032486536,
    "kqds5r":  3.52602751750509,
    "kqds6r":  1.46366981625729,
    "kqds7r": -4.90898381832254,
})

# ds_in quads (before arc)
env.new("qds7l", xt.Quadrupole, length="lqds7", k1="kqds7l") 
env.new("qds6l", xt.Quadrupole, length="lqds6", k1="kqds6l")
env.new("qds5l", xt.Quadrupole, length="lqds5", k1="kqds5l")
env.new("qds4l", xt.Quadrupole, length="lqds4", k1="kqds4l")
env.new("qds3l", xt.Quadrupole, length="lqds3", k1="kqds3l")
env.new("qds2l", xt.Quadrupole, length="lqds2", k1="kqds2l")
env.new("qds1l", xt.Quadrupole, length="lqds1", k1="kqds1l")

# ds_out quads (after arc)
env.new("qds4r", xt.Quadrupole, length="lqds4", k1="kqds4r")
env.new("qds1r", xt.Quadrupole, length="lqds1", k1="kqds1r")
env.new("qds2r", xt.Quadrupole, length="lqds2", k1="kqds2r")
env.new("qds3r", xt.Quadrupole, length="lqds3", k1="kqds3r")
env.new("qds5r", xt.Quadrupole, length="lqds5", k1="kqds5r")
env.new("qds6r", xt.Quadrupole, length="lqds6", k1="kqds6r")
env.new("qds7r", xt.Quadrupole, length="lqds7", k1="kqds7r")

# ---ds dipole---
env["ldip1"] = "0.46-0.03-0.04"
env["adip1"] = "(1.74)*pi/180."
env["bdip1"] = "brho*adip1/ldip1"   # [T]
env["kdip"] = 0

env.new("dip1", xt.Bend, length="ldip1", angle="adip1", k1="kdip")

# ---ds sexts---
env["lsxt"] = "4*((0.15+0.0)/4)"

env.vars.update({
    "ksxd5": 0,
    "ksxf5": 0,
})
env["ksxd6"] = "ksxd5"
env["ksxf6"] = "ksxf5"

# .seq: divide sext into 4 small sextupoles
# here: integrate with 4 uniform kicks
# note: but this doesnt sample 4 times inside sexts, use slicing mode='thick' for that
env.new("sxd6", xt.Sextupole, length="lsxt", k2="ksxd6", num_multipole_kicks=4, integrator="uniform")
env.new("sxf6", xt.Sextupole, length="lsxt", k2="ksxf6", num_multipole_kicks=4, integrator="uniform")
env.new("sxf5", xt.Sextupole, length="lsxt", k2="ksxf5", num_multipole_kicks=4, integrator="uniform")
env.new("sxd5", xt.Sextupole, length="lsxt", k2="ksxd5", num_multipole_kicks=4, integrator="uniform")

env.new("emkrds", xt.Marker)
env.new("smkrds", xt.Marker)

#########################################
# arc cell: fodo elements
#########################################

# ---arc quads---
env["lqa"] = 0.23
env["lqf2"] = "lqa"
env["lqd2"] = "lqa"

env.vars.update({
    "kqf2":  4.58245767969664,
    "kqd2": -4.27499818520182,
})

env.new("qf2", xt.Quadrupole, length="lqf2", k1="kqf2")
env.new("qd2", xt.Quadrupole, length="lqd2", k1="kqd2")

# ---arc dipoles---
env["ldip2_1"] = "0.25+0.015"
env["adip2_1"] = "(1.57+0.0)*pi/180."
env["bdip2_1"] = "brho*adip2_1/ldip2_1"   # [T]

env["ldip2"] = "0.25+0.015"
env["adip2"] = "(1.57+0.0)*pi/180."
env["bdip2"] = "brho*adip2/ldip2"   # [T]

env.new("dip2_1", xt.Bend, length="ldip2_1", angle="adip2_1", k1="kdip")
env.new("dip2",   xt.Bend, length="ldip2",   angle="adip2",   k1="kdip")

# ---arc sexts---
env.vars.update({
    "ksxf1":  165.63891743266,
    "ksxd1": -199.302921688274,
})
env["ksxf2"] = "ksxf1"
env["ksxd2"] = "ksxd1"
env["ksxf3"] = "ksxf1"
env["ksxd3"] = "ksxd1"

env.new("sxf1", xt.Sextupole, length="lsxt", k2="ksxf1", num_multipole_kicks=4, integrator="uniform")
env.new("sxd1", xt.Sextupole, length="lsxt", k2="ksxd1", num_multipole_kicks=4, integrator="uniform")
env.new("sxf2", xt.Sextupole, length="lsxt", k2="ksxf2", num_multipole_kicks=4, integrator="uniform")
env.new("sxd2", xt.Sextupole, length="lsxt", k2="ksxd2", num_multipole_kicks=4, integrator="uniform")
env.new("sxf3", xt.Sextupole, length="lsxt", k2="ksxf3", num_multipole_kicks=4, integrator="uniform")
env.new("sxd3", xt.Sextupole, length="lsxt", k2="ksxd3", num_multipole_kicks=4, integrator="uniform")

env.new("smkrfd", xt.Marker)
env.new("emkrfd", xt.Marker)

#########################################
# arc cells: dispersion suppressors and fodo
#########################################
# arc = ds_in + 18 fodo + ds_out
# the arc fodo cells are identical in practice (parameter values)
# but they contain sexts of three different families (sxf1,2,3)

# .seq: arc1_ds_in, s = 6.51 -> 11.31
s0, s1 = 6.51, 11.31
env.new_line(
    name="ds_in",
    length=s1 - s0,
    components=[
        env.place(env.new("sfdq1.ds_in", "sfdq1"), anchor="center", at=(6.5675 + 6.6825)/2 - s0),
        env.place(env.new("qds7l.ds_in", "qds7l"), anchor="center", at=(7.0 + 7.12)/2 - s0),
        env.place(env.new("qds6l.ds_in", "qds6l"), anchor="center", at=(7.44 + 7.56)/2 - s0),
        env.place(env.new("qds5l.ds_in", "qds5l"), anchor="center", at=(7.88 + 8.0)/2 - s0),
        env.place(env.new("dip1.ds_in", "dip1"), anchor="center", at=8.455 - s0),
        env.place(env.new("qds3l.ds_in", "qds3l"), anchor="center", at=(8.91 + 9.03)/2 - s0),
        env.place(env.new("sxd6.ds_in", "sxd6"), anchor="center", at=(9.30875 + 9.42125)/2 - s0),
        env.place(env.new("qds2l.ds_in", "qds2l"), anchor="center", at=(9.7 + 9.82)/2 - s0),
        env.place(env.new("qds1l.ds_in", "qds1l"), anchor="center", at=(10.14 + 10.26)/2 - s0),
        env.place(env.new("sxf6.ds_in", "sxf6"), anchor="center", at=(10.53875 + 10.65125)/2 - s0),
        env.place(env.new("qds4l.ds_in", "qds4l"), anchor="center", at=(10.93 + 11.05)/2 - s0),
    ],
)

# .seq: arc1_fodo_1, s = 11.31 -> 13.35
s0, s1 = 11.31, 13.35
env.new_line(
    name="fodo_1",
    length=s1 - s0,
    components=[
        env.place(env.new("qf2.fodo_1", "qf2"), anchor="center", at=(11.3675 + 11.4825)/2 - s0),
        env.place(env.new("sxf1.fodo_1", "sxf1"), anchor="center", at=(11.67875 + 11.79125)/2 - s0),
        env.place(env.new("dip2_1.fodo_1", "dip2_1"), anchor="center", at=12.0625 - s0),
        env.place(env.new("sxd1.fodo_1", "sxd1"), anchor="center", at=(12.33375 + 12.44625)/2 - s0),
        env.place(env.new("qd2.fodo_1", "qd2"), anchor="center", at=(12.6425 + 12.7575)/2 - s0),
        env.place(env.new("dip2.fodo_1", "dip2"), anchor="center", at=13.0675 - s0),
    ],
)

# .seq: arc1_fodo_2, s = 13.35 -> 15.39
s0, s1 = 13.35, 15.39
env.new_line(
    name="fodo_2",
    length=s1 - s0,
    components=[
        env.place(env.new("qf2.fodo_2", "qf2"), anchor="center", at=(13.4075 + 13.5225)/2 - s0),
        env.place(env.new("sxf2.fodo_2", "sxf2"), anchor="center", at=(13.71875 + 13.83125)/2 - s0),
        env.place(env.new("dip2_1.fodo_2", "dip2_1"), anchor="center", at=14.1025 - s0),
        env.place(env.new("sxd2.fodo_2", "sxd2"), anchor="center", at=(14.37375 + 14.48625)/2 - s0),
        env.place(env.new("qd2.fodo_2", "qd2"), anchor="center", at=(14.6825 + 14.7975)/2 - s0),
        env.place(env.new("dip2.fodo_2", "dip2"), anchor="center", at=15.1075 - s0),
    ],
)

# .seq: arc1_fodo_3, s = 15.39 -> 17.43
s0, s1 = 15.39, 17.43
env.new_line(
    name="fodo_3",
    length=s1 - s0,
    components=[
        env.place(env.new("qf2.fodo_3", "qf2"), anchor="center", at=(15.4475 + 15.5625)/2 - s0),
        env.place(env.new("sxf3.fodo_3", "sxf3"), anchor="center", at=(15.75875 + 15.87125)/2 - s0),
        env.place(env.new("dip2_1.fodo_3", "dip2_1"), anchor="center", at=16.1425 - s0),
        env.place(env.new("sxd3.fodo_3", "sxd3"), anchor="center", at=(16.41375 + 16.52625)/2 - s0),
        env.place(env.new("qd2.fodo_3", "qd2"), anchor="center", at=(16.7225 + 16.8375)/2 - s0),
        env.place(env.new("dip2.fodo_3", "dip2"), anchor="center", at=17.1475 - s0),
    ],
)

# .seq: arc1_ds_out, s = 48.03 -> 52.83
s0, s1 = 48.03, 52.83
env.new_line(
    name="ds_out",
    length=s1 - s0,
    components=[
        env.place(env.new("qf2.ds_out", "qf2"), anchor="center", at=(48.0875 + 48.2025)/2 - s0),
        env.place(env.new("qds4r.ds_out", "qds4r"), anchor="center", at=(48.52 + 48.64)/2 - s0),
        env.place(env.new("sxf5.ds_out", "sxf5"), anchor="center", at=(48.91875 + 49.03125)/2 - s0),
        env.place(env.new("qds1r.ds_out", "qds1r"), anchor="center", at=(49.31 + 49.43)/2 - s0),
        env.place(env.new("qds2r.ds_out", "qds2r"), anchor="center", at=(49.75 + 49.87)/2 - s0),
        env.place(env.new("sxd5.ds_out", "sxd5"), anchor="center", at=(50.14875 + 50.26125)/2 - s0),
        env.place(env.new("qds3r.ds_out", "qds3r"), anchor="center", at=(50.54 + 50.66)/2 - s0),
        env.place(env.new("dip1.ds_out", "dip1"), anchor="center", at=51.115 - s0),
        env.place(env.new("qds5r.ds_out", "qds5r"), anchor="center", at=(51.57 + 51.69)/2 - s0),
        env.place(env.new("qds6r.ds_out", "qds6r"), anchor="center", at=(52.01 + 52.13)/2 - s0),
        env.place(env.new("qds7r.ds_out", "qds7r"), anchor="center", at=(52.45 + 52.57)/2 - s0),
    ],
)

#########################################
# wiggler straight elements
#########################################
env["lwglq"] = 0.14 * 2

env.vars.update({
    "kfdq2w": -4.85336360379329,
    "kwglq1":  2.83608955733159,
    "kwglq2":  2.44311386895115,
    "kwglq3": -3.90824005195679,
    "kwglq4": -2.45456706444058,
    "kwglq5":  4.58256257069845,
})

env.new("fdq2w", xt.Quadrupole, length="lwglq", k1="kfdq2w")
env.new("wglq1", xt.Quadrupole, length="lwglq", k1="kwglq1")
env.new("wglq2", xt.Quadrupole, length="lwglq", k1="kwglq2")
env.new("wglq3", xt.Quadrupole, length="lwglq", k1="kwglq3")
env.new("wglq4", xt.Quadrupole, length="lwglq", k1="kwglq4")
env.new("wglq5", xt.Quadrupole, length="lwglq", k1="kwglq5")

env.new("smkrwgl", xt.Marker)
env.new("emkrwgl", xt.Marker)

#########################################
# wiggler parameters
#########################################
env["lw"] = 0.05                        # wiggler period [m]
env["ldrift"] = 0.00236788163577        # [m]
env["lpole"] = "lw/2-2*ldrift"          # [m] # is 0.02026423672846
env["bs"] = "bw*lw/(pi*lpole)"          # hard-edge pole field [T]
env["angwig"] = "lpole*0.2998*bs/e0"    # [rad]
## lpole>ldrift, the pole is filling more the wiggler period-this (to maximize U_0?); check Wiedemann hard edge wiggler conditions
## so the sin(kz) field is not a good approx. maybe a fourier sum of with xt.SplineBoris.

#########################################
# wiggler poles
#########################################

'''
# MAD-X lattice definition of wiggle poles
# This definition distorts
wigpolepos = env.new(
    "wigpolepos", xt.Bend,
    length="lpole",
    angle="angwig",
    edge_entry_angle="angwig*0.5",
    edge_exit_angle="angwig*0.5",
)

wigpoleneg = env.new(
    "wigpoleneg", xt.Bend,
    length="lpole",
    angle="-angwig",
    edge_entry_angle="-angwig*0.5",
    edge_exit_angle="-angwig*0.5",
)

wighalfpolepos = env.new(
    "wighalfpolepos", xt.Bend,
    length="lpole",
    angle="angwig*0.5",
    edge_entry_angle="angwig*0.25",
    edge_exit_angle="angwig*0.25",
)
'''
# RBend defined by k0
env["wigg_k0_pos"] = "angwig/lpole"
env["wigg_k0_neg"] = "-angwig/lpole"
env["wigg_k0_halfpos"] = "angwig*0.5/lpole"

env["wigg_fdown_pos"] = "angwig*0.5"
env["wigg_fdown_neg"] = "-angwig*0.5"
env["wigg_fdown_halfpos"] = "angwig*0.25"

# This definition has the reference trajectory follow the ring geometry
# and the closed orbit wiggling around it.
wigpolepos = env.new(
    "wigpolepos", xt.RBend,
    length_straight="lpole",
    angle=0.0,
    k0="wigg_k0_pos",
    k0_from_h=False,
    edge_entry_angle=0.0,
    edge_exit_angle=0.0,
    edge_entry_angle_fdown="wigg_fdown_pos",
    edge_exit_angle_fdown="wigg_fdown_pos",
    edge_entry_model="linear",
    edge_exit_model="linear",
    rbend_model="straight-body",
)

wigpoleneg = env.new(
    "wigpoleneg", xt.RBend,
    length_straight="lpole",
    angle=0.0,
    k0="wigg_k0_neg",
    k0_from_h=False,
    edge_entry_angle=0.0,
    edge_exit_angle=0.0,
    edge_entry_angle_fdown="wigg_fdown_neg",
    edge_exit_angle_fdown="wigg_fdown_neg",
    edge_entry_model="linear",
    edge_exit_model="linear",
    rbend_model="straight-body",
)

wighalfpolepos = env.new(
    "wighalfpolepos", xt.RBend,
    length_straight="lpole",
    angle=0.0,
    k0="wigg_k0_halfpos",
    k0_from_h=False,
    edge_entry_angle=0.0,
    edge_exit_angle=0.0,
    edge_entry_angle_fdown="wigg_fdown_halfpos",
    edge_exit_angle_fdown="wigg_fdown_halfpos",
    ## consider _entry = 0 and _exit=angwig/2 for first halfpole, and vice-versa for last
    ## madx gives 1/4 for both edges (the mean), which gives the same total overall focusing
    ## and spreads it evenly across the 2 entry/exit edges
    edge_entry_model="linear",
    edge_exit_model="linear",
    rbend_model="straight-body",
)

# drifts between poles
wigdrift = env.new("wigdrift", xt.Drift, length="2*ldrift")
wigdrift_end = env.new("wigdrift_end", xt.Drift, length="ldrift")

wglinm = env.new("wglinm", xt.Marker)
wgloutm = env.new("wgloutm", xt.Marker)

#########################################
# wiggler build
#########################################

wig_components = [wglinm, wigdrift_end, wighalfpolepos, wigdrift]  # START with one halfpolepos and drift

for i in range(139):    # -> then alternating between 139 poles (70 poleneg and 69 polepos and drifts)
    wig_components.append(wigpoleneg if (i % 2 == 0) else wigpolepos)
    wig_components.append(wigdrift)

wig_components += [wighalfpolepos, wigdrift_end, wgloutm]  # -> FINISH by adding one halfpolepos

env.new_line(name="wiggler", components=wig_components)
env["wiggler"].replace_all_repeated_elements()

#########################################
# wiggler straight cells
#########################################
# wiggler straight = wgl_in + wiggler + wgl_triplet + wiggler + wgl_triplet + wiggler + wgl_out

# .seq: wiggler straight 1, before wgl1_wiggler_1, s = 52.83 -> 55.37
s0, s1 = 52.83, 55.37
env.new_line(
    name="wgl_in",
    length=s1 - s0,
    components=[
        env.place(env.new("sfdq1.wgl_in", "sfdq1"), anchor="center", at=(52.8875 + 53.0025)/2 - s0),
        env.place(env.new("fdq2w.wgl_in", "fdq2w"), anchor="center", at=(53.36 + 53.5)/2 - s0),
        env.place(env.new("wglq1.wgl_in", "wglq1"), anchor="center", at=(54.02 + 54.16)/2 - s0),
        env.place(env.new("wglq2.wgl_in", "wglq2"), anchor="center", at=(54.5 + 54.64)/2 - s0),
        env.place(env.new("wglq3.wgl_in", "wglq3"), anchor="center", at=(54.98 + 55.12)/2 - s0),
    ],
)

# .seq: wiggler straight 1, between wgl1_wiggler_1 and wgl1_wiggler_2, s = 58.895 -> 60.535
s0, s1 = 58.895, 60.535
env.new_line(
    name="wgl_triplet",
    length=s1 - s0,
    components=[
        env.place(env.new("wglq4.wgl_triplet.1", "wglq4"), anchor="center", at=(59.145 + 59.285)/2 - s0),
        env.place(env.new("wglq5.wgl_triplet", "wglq5"), anchor="center", at=(59.645 + 59.785)/2 - s0),
        env.place(env.new("wglq4.wgl_triplet.2", "wglq4"), anchor="center", at=(60.145 + 60.285)/2 - s0),
    ],
)

# .seq: wiggler straight 1, after wgl1_wiggler_3, s = 69.225 -> 71.535
s0, s1 = 69.225, 71.535
env.new_line(
    name="wgl_out",
    length=s1 - s0,
    components=[
        env.place(env.new("wglq3.wgl_out", "wglq3"), anchor="center", at=(69.475 + 69.615)/2 - s0),
        env.place(env.new("wglq2.wgl_out", "wglq2"), anchor="center", at=(69.955 + 70.095)/2 - s0),
        env.place(env.new("wglq1.wgl_out", "wglq1"), anchor="center", at=(70.435 + 70.575)/2 - s0),
        env.place(env.new("fdq2w.wgl_out", "fdq2w"), anchor="center", at=(71.095 + 71.235)/2 - s0),
    ],
)

#########################################
# rf straight elements
#########################################
env["lqcrf"] = 0.11 * 2
env["lqrf"] = 0.11 * 2
env["lagca1"] = 0.48

env.vars.update({
    "kqcrf1":  0.560046481626606,
    "kqcrf2": -0.541574148784801,
    "kqcrf3": -1.8542742519844,
    "kqcrf4": -2.11411576552586,
    "kqcrf5": -0.344242832098542,
    "kqcrf6":  0.501048538503829,
    "kqrf1":  1.68969336438025,
    "kqrf2": -3.85411572230428,
})

env.new("qcrf1", xt.Quadrupole, length="lqcrf", k1="kqcrf1")
env.new("qcrf2", xt.Quadrupole, length="lqcrf", k1="kqcrf2")
env.new("qcrf3", xt.Quadrupole, length="lqcrf", k1="kqcrf3")
env.new("qcrf4", xt.Quadrupole, length="lqcrf", k1="kqcrf4")
env.new("qcrf5", xt.Quadrupole, length="lqcrf", k1="kqcrf5")
env.new("qcrf6", xt.Quadrupole, length="lqcrf", k1="kqcrf6")
env.new("qrf1",  xt.Quadrupole, length="lqrf",  k1="kqrf1")
env.new("qrf2",  xt.Quadrupole, length="lqrf",  k1="kqrf2")

# ---rf cavity---
env["lca1"] = 1.06        # [m] thick cavity
env["voltca1"] = 4        # [MV]

env.new("ca1", xt.Cavity, length="lca1", voltage="voltca1*1e6",
        frequency=460.373926576171e6, phase="lagca1*2*pi")   # madx -> xsuite: freq [MHz] -> [Hz], lag [2pi] -> phase [rad]

env.new("smkrrf", xt.Marker)
env.new("emkrrf", xt.Marker)

#########################################
# rf straight cells
#########################################
# rf straight = rf_in + rf_cavity_section + rf_out

# .seq: rf straight, before rf_cavity_section, s = 117.855 -> 121.29
s0, s1 = 117.855, 121.29
env.new_line(
    name="rf_in",
    length=s1 - s0,
    components=[
        env.place(env.new("sfdq1.rf_in", "sfdq1"), anchor="center", at=(117.9125 + 118.0275)/2 - s0),
        env.place(env.new("qcrf1.rf_in", "qcrf1"), anchor="center", at=(118.475 + 118.585)/2 - s0),
        env.place(env.new("qcrf2.rf_in", "qcrf2"), anchor="center", at=(118.915 + 119.025)/2 - s0),
        env.place(env.new("qcrf3.rf_in", "qcrf3"), anchor="center", at=(119.355 + 119.465)/2 - s0),
        env.place(env.new("qcrf4.rf_in", "qcrf4"), anchor="center", at=(119.91 + 120.02)/2 - s0),
        env.place(env.new("qcrf5.rf_in", "qcrf5"), anchor="center", at=(120.35 + 120.46)/2 - s0),
        env.place(env.new("qcrf6.rf_in", "qcrf6"), anchor="center", at=(120.79 + 120.9)/2 - s0),
    ],
)

# .seq: rf_cavity_section, s = 121.29 -> 128.235
s0, s1 = 121.29, 128.235
env.new_line(
    name="rf_cavity_section",
    length=s1 - s0,
    components=[
        env.place(env.new("smkrrf.rf_cavity_section", "smkrrf"), at=0.0),
        env.place(env.new("sfdq1.rf_cavity_section.1", "sfdq1"), anchor="center", at=(121.3475 + 121.4625)/2 - s0),
        env.place(env.new("qrf1.rf_cavity_section.1", "qrf1"), anchor="center", at=(121.755 + 121.865)/2 - s0),
        env.place(env.new("qrf2.rf_cavity_section.1", "qrf2"), anchor="center", at=(122.155 + 122.265)/2 - s0),
        env.place(env.new("ca1.rf_cavity_section.1", "ca1"), anchor="center", at=123.0 - s0),
        env.place(env.new("qrf2.rf_cavity_section.2", "qrf2"), anchor="center", at=(123.735 + 123.845)/2 - s0),
        env.place(env.new("qrf1.rf_cavity_section.2", "qrf1"), anchor="center", at=(124.135 + 124.245)/2 - s0),
        env.place(env.new("sfdq1.rf_cavity_section.2", "sfdq1"), anchor="center", at=(124.5375 + 124.6525)/2 - s0),
        env.place(env.new("qrf1.rf_cavity_section.3", "qrf1"), anchor="center", at=(124.945 + 125.055)/2 - s0),
        env.place(env.new("qrf2.rf_cavity_section.3", "qrf2"), anchor="center", at=(125.345 + 125.455)/2 - s0),
        env.place(env.new("ca1.rf_cavity_section.2", "ca1"), anchor="center", at=126.19 - s0),
        env.place(env.new("qrf2.rf_cavity_section.4", "qrf2"), anchor="center", at=(126.925 + 127.035)/2 - s0),
        env.place(env.new("qrf1.rf_cavity_section.4", "qrf1"), anchor="center", at=(127.325 + 127.435)/2 - s0),
        env.place(env.new("sfdq1.rf_cavity_section.3", "sfdq1"), anchor="center", at=(127.7275 + 127.8425)/2 - s0),
        env.place(env.new("emkrrf.rf_cavity_section", "emkrrf"), at=127.9 - s0),
    ],
)

# .seq: rf straight, after rf_cavity_section, s = 128.235 -> 131.105
s0, s1 = 128.235, 131.105
env.new_line(
    name="rf_out",
    length=s1 - s0,
    components=[
        env.place(env.new("qcrf6.rf_out", "qcrf6"), anchor="center", at=(128.29 + 128.4)/2 - s0),
        env.place(env.new("qcrf5.rf_out", "qcrf5"), anchor="center", at=(128.73 + 128.84)/2 - s0),
        env.place(env.new("qcrf4.rf_out", "qcrf4"), anchor="center", at=(129.17 + 129.28)/2 - s0),
        env.place(env.new("qcrf3.rf_out", "qcrf3"), anchor="center", at=(129.725 + 129.835)/2 - s0),
        env.place(env.new("qcrf2.rf_out", "qcrf2"), anchor="center", at=(130.165 + 130.275)/2 - s0),
        env.place(env.new("qcrf1.rf_out", "qcrf1"), anchor="center", at=(130.605 + 130.715)/2 - s0),
    ],
)

####################################################################
############ build dr sections with whole element cells ############
####################################################################
# ARCS (with their dispersion suppressors ds_1 ... ds_12)
for nn in range(1, env["narc"] + 1):
    env["ds_" + str(2*nn - 1)] = env["ds_in"].clone(suffix=f"arc{nn}_ds_in")

    cells = []
    for ii in range(env["nfodo"]):     # fodo_1, fodo_2, fodo_3 sextupole families repeat along the arc
        new_cell = env[f"fodo_{ii % 3 + 1}"].clone(suffix=f"arc{nn}_fodo_{ii+1}")
        cells.append(new_cell)

    env.new_line(
        name=f"arc_{nn}",
        components=cells)

    env["ds_" + str(2*nn)] = env["ds_out"].clone(suffix=f"arc{nn}_ds_out")

# WIGGLER STRAIGHTS
for nn in range(1, env["nwgl_straight"] + 1):
    env.new_line(
        name=f"wgl_straight_{nn}",
        components=[
            env["wgl_in"].clone(suffix=f"wgl{nn}"),
            env["wiggler"].clone(suffix=f"wgl{nn}_wiggler_1"), # distinguish 1st, 2nd and 3rd wiggler
            env["wgl_triplet"].clone(suffix=f"wgl{nn}_1"),
            env["wiggler"].clone(suffix=f"wgl{nn}_wiggler_2"),
            env["wgl_triplet"].clone(suffix=f"wgl{nn}_2"),
            env["wiggler"].clone(suffix=f"wgl{nn}_wiggler_3"),
            env["wgl_out"].clone(suffix=f"wgl{nn}"),
        ])

# RF STRAIGHT
env.new_line(
    name="rf_straight",
    components=[
        env["rf_in"],
        env["rf_cavity_section"],
        env["rf_out"],
    ])

# INJECTION STRAIGHTS
env["inj_straight_1b"] = env["inj_b"].clone(suffix="inj1")
env["inj_straight_1a"] = env["inj_a"].clone(suffix="inj1")
env["inj_straight_2"] = env["inj_a"].clone(suffix="inj2") + env["inj_b"].clone(suffix="inj2")
## maybe make one whole inj_straight_1 and start ring at its start?
## this doesnt contain half-elements tho, so it is "physical" and it keeps the symmetric view of the ring

#########################################
# dr build
#########################################

env["fcc_dr"] = (
    env["inj_straight_1b"]
    + env["ds_1"] + env["arc_1"] + env["ds_2"]
    + env["wgl_straight_1"]
    + env["ds_3"] + env["arc_2"] + env["ds_4"]
    + env["rf_straight"]
    + env["ds_5"] + env["arc_3"] + env["ds_6"]
    + env["wgl_straight_2"]
    + env["ds_7"] + env["arc_4"] + env["ds_8"]
    + env["inj_straight_2"]
    + env["ds_9"] + env["arc_5"] + env["ds_10"]
    + env["wgl_straight_3"]
    + env["ds_11"] + env["arc_6"] + env["ds_12"]
    + env["inj_straight_1a"]
)

## Construct cells for matching ##
# .seq lattice has two types of amrkers: in drifts (which we have kept above) and 
# inside quads, which we did not include above as this would split the quad in two thick slices.
# A shallow copy of the ring is created and the markers are inserted to define the "matching cells"
ring = env["fcc_dr"].copy(shallow=True)

seq_markers = [   # ("marker.cell.cell_instance", quad at whose centre it sits);
    # dispersion suppressor cells in straight -> arc
    ("emkrds.ds_in.arc1_ds_in",   "sfdq1.ds_in.arc1_ds_in"),
    ("smkrds.ds_in.arc1_ds_in",   "qf2.fodo_1.arc1_fodo_1"),
    # FODO cells, one of each family (fodo_1, fodo_2, fodo_3), here 
    ("smkrfd.fodo_1.arc1_fodo_7", "qf2.fodo_1.arc1_fodo_7"),
    ("emkrfd.fodo_1.arc1_fodo_7", "qf2.fodo_2.arc1_fodo_8"),
    ("smkrfd.fodo_2.arc1_fodo_8", "qf2.fodo_2.arc1_fodo_8"),
    ("emkrfd.fodo_2.arc1_fodo_8", "qf2.fodo_3.arc1_fodo_9"),
    ("smkrfd.fodo_3.arc1_fodo_9", "qf2.fodo_3.arc1_fodo_9"),
    ("emkrfd.fodo_3.arc1_fodo_9", "qf2.fodo_1.arc1_fodo_10"),
    # dispersion suppressor cells arc -> straight 
    ("smkrds.ds_out.arc1_ds_out", "qf2.ds_out.arc1_ds_out"),
    ("emkrds.ds_out.arc1_ds_out", "sfdq1.wgl_in.wgl1"),
    # wiggler straight
    ("smkrwgl.wgl_in.wgl1",       "sfdq1.wgl_in.wgl1"),
    ("emkrwgl.wgl_out.wgl1",      "sfdq1.ds_in.arc2_ds_in"),
    # rf straight: can be matched at entrance/exit with the ds markers of arcs 2 and 3
    ("emkrds.ds_out.arc2_ds_out", "sfdq1.rf_in"),
    ("emkrds.ds_in.arc3_ds_in",   "sfdq1.ds_in.arc3_ds_in"),
    # injection straight: can be matched at entrance/exit with the ds markers of arcs 4 and 5
    ("emkrds.ds_out.arc4_ds_out", "sfdq1.inj_a.inj2"),
    ("emkrds.ds_in.arc5_ds_in",   "sfdq1.ds_in.arc5_ds_in"),
]
# Insert markers inside quad center
for mkr, quad in seq_markers:
    # marker prototypes (e.g. "emkrds") were defined as elements in their respective regions
    env.new(name=mkr, prototype=mkr.split(".")[0])    
ring.insert([env.place(mkr, at=0, from_=quad) for mkr, quad in seq_markers])   # insert markers at the quad centres
env["fcc_dr_markers"] = ring

# build "matching cells" like .seq
env["fodo_1_s"] = ring.select("smkrfd.fodo_1.arc1_fodo_7", "emkrfd.fodo_1.arc1_fodo_7")         # periodic arc cells
env["fodo_2_s"] = ring.select("smkrfd.fodo_2.arc1_fodo_8", "emkrfd.fodo_2.arc1_fodo_8")
env["fodo_3_s"] = ring.select("smkrfd.fodo_3.arc1_fodo_9", "emkrfd.fodo_3.arc1_fodo_9")
env["ds_in_s"] = ring.select("emkrds.ds_in.arc1_ds_in", "smkrds.ds_in.arc1_ds_in")              # straight -> arc
env["ds_out_s"] = ring.select("smkrds.ds_out.arc1_ds_out", "emkrds.ds_out.arc1_ds_out")         # arc -> straight
env["wgl_straight_s"] = ring.select("smkrwgl.wgl_in.wgl1", "emkrwgl.wgl_out.wgl1")              # wiggler straight
env["rf_straight_s"] = ring.select("emkrds.ds_out.arc2_ds_out", "emkrds.ds_in.arc3_ds_in")      # rf straight
env["inj_straight_s"] = ring.select("emkrds.ds_out.arc4_ds_out", "emkrds.ds_in.arc5_ds_in")     # injection straight 2
