# CIRCE tutorial 

The repository aims at providing a minimal application of the CIRCE methodology (_Calibration des Incertitudes Relatives aux Corrélations Elementaires_). The goal of the tutorial is to calibrate a wall shear stress coefficient on a synthetic dataset.  

It consists of 4 Python scripts:

- `data.py` helps to view the relation betwenn the (fictious) experimental data and the thermohydraulic correlations predictions; 
- `circe_pdc` performs the estimation of CIRCE's parameters, thanks to the [URANIE](https://uranie.cea.fr/index) plateform;
- `nec.py` performs the estimation of the Normalized Error Coefficients (NEC);
- `verif.py` computes the standardized residuals for comparison with a standard Gaussian distribution;
- `propag.py` performs a propagation of the uncertainty calibrated using CIRCE on the wall shear stress coefficient.  

