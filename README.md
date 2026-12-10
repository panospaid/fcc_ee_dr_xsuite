# fcc_ee_dr_xsuite
The FCCee positron damping ring lattice built in Xsuite.

The build follows the MAD-X lattice from: https://gitlab.cern.ch/acc-models/fcc/acc-models-fcc-ee-inj-dr

The mad-x lattice was cloned and comments added to distinguish ring sections.
A notebook for consistency checks between the two lattices is provided.

## Dependencies

- python 3.14.10
- xtrack 0.119.4
- xpart 0.23.25
- xobjects 0.8.0
- xdeps 0.11.2
- numpy 2.5.5
- matplotlib 3.11.2 (for the notebook only)
- ipympl 0.10.0 (for the notebook only, needed by %matplotlib widget)
