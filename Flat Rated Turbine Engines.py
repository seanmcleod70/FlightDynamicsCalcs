import marimo

__generated_with = "0.23.15"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Flat Rated Turbine Engines

    Some notes on flat rated turbine engines and the potential modelling of them in JSBSim, and making use of the General Electric
    CF6-80C2D1F engine as an example.

    First order thrust calculation:

    $$\LARGE F=\dot{m}_{\text{eng}}(v_e – v_0)$$

    $$\LARGE \dot{m}=\rho vA$$

    $v_0$ - free stream velocity

    $v_e$ - exit velocity

    The thrust is proportional to the mass flow rate $\dot{m}$, which is proportional to the air density and the velocity
    imparted by the fan's rotational speed.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    For a given pressure altitude the air density varies and therefore the thrust varies as the outside air temperature (OAT)
    varies assuming a constant fan speed (N1), as shown in figure 1.

    {mo.image('public/FlatRatedTurbine/FlateRateGraph1.png', width=600, caption='Figure 1')}

    Most modern turbine engines include a FADEC (Full Authority Digital Engine Control) unit which is designed to produce a constant thrust
    output over a range of ambient temperatures, as shown above in figure 1. The maximum ambient temperature up to which this constant
    thrust is available is specified in terms of a delta temperature relative to the ISA standard day temperature for the pressure
    altitude. Figure 1 above shows an example for an engine rated for ISA +15, i.e. an ambient temperature of 30°C for a sea level
    altitude.

    {mo.image('public/FlatRatedTurbine/FlateRateGraph2.png', width=600, caption='Figure 2')}

    Typically the maximum EGT limit of the engine sets the limit for the maximum ambient temperature for which the flat rated thrust
    can be produced. Figure 2 above shows an example for a sea level altitude with a range of ambient temperatures. At the lower ambient
    temperatures a lower $N_1$ value is required to generate the flat rated thrust value given the higher air density. As the ambient
    temerpature increases from point A to point B a larger $N_1$ is required given that the air density is decreasing. As the $N_1$
    increases from point A to B the EGT also increases. At point B, the "corner temperature" is reached when the EGT reaches the engine's
    maximum allowed EGT. From point B to C the FADEC will reduce/limit the maximum $N_1$ in order to keep the EGT at the maximum EGT,
    however the combination of decreasing air density from B to C plus the decrease in $N_1$ from B to C results in a reduction in thrust
    from B to C.

    Turbine engines typically have a maximum rated thrust for take-off and go-around (TOGA) available for on the order of 5 minutes and
    a separate slightly lower rated thrust for continuous operation. There is typically a different flat rated temperature/corner
    temperature for the two, which is visible in figure 2, e.g. ISA +15 for TOGA and ISA +10 for max continuous thrust.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## General Electric CF6-80C2D1F

    From the [EASA Type Certificate Data Sheet - General Electric CF6-80 Series](https://www.easa.europa.eu/en/downloads/136365/en):

    |Parameter|Take-off (5 mins)|Maximum Continuous|
    |---------|-----------------|------------------|
    |Thrust|60,690 lbf|56,730 lbf|
    |Max EGT|960°C|925°C|
    |Flat Rating|30°C|25°C|

    |N1 Max RPM|N2 Max RPM|
    |----------|----------|
    |3,854rpm (117.5%)|11,055 rpm (112.5%)|

    > Take-off thrust and Maximum Continuous thrust is flat rated up to ambient temperature of 30°C / 25°C.

    This is for sea level pressure altitude, so effectively ISA +15 and ISA +10, which can be seen based on the corner
    temperature/$N_1$ in the FCOM tables below.

    From the [KLM MD-11 FCOM Volume 4](https://www.scribd.com/document/756432113/Md11-Flight-Crew-Operating-Manual-Vol-4-Rev-55-Klm)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Full - Take-off $N_1$ Settings

    |Pressure Altitude (ft)|-30°C|-20°C|-10°C|0°C|10°C|20°C|30°C|40°C|50°C|ISA °C|ISA +15°C|
    |----------------------|-----|-----|-----|---|----|----|----|----|----|---------|------|
    |10,000|107.5|109.5|111.4|113.2|<mark>114.9</mark>|112.9|110.8|109.2|107.9|-4.8°C|10.2°C|
    |9,000|107.0|109.0|110.9|112.7|<mark>114.4</mark>|113.0|110.8|109.0|107.7|-2.8°C|12.2°C|
    |8,000|106.6|108.5|110.4|112.2|<mark>114.0</mark>|113.1|110.8|108.9|107.6|-0.8°C|14.2°C|
    |7,000|105.8|107.7|109.5|111.3|113.1|<mark>113.2</mark>|111.1|108.9|107.6|1.1°C|16.1°C|
    |6,000|104.9|106.8|108.6|110.3|112.1|<mark>113.3</mark>|111.3|108.9|107.6|3.1°C|18.1°C|
    |5,000|104.2|106.0|107.9|109.6|111.4|<mark>113.2</mark>|111.2|108.8|107.5|5.1°C|20.1°C|
    |4,000|103.4|105.3|107.1|108.9|110.7|<mark>112.4</mark>|111.3|109.0|107.5|7.1°C|22.1°C|
    |3,000|102.7|104.5|106.4|108.2|110.0|<mark>111.8</mark>|111.3|109.2|107.3|9.1°C|24.1°C|
    |2,000|101.9|103.8|105.6|107.5|109.2|111.0|<mark>111.3</mark>|109.4|107.3|11.0°C|26.0°C|
    |1,000|101.2|103.1|104.9|106.8|108.5|110.3|<mark>111.4</mark>|109.5|107.4|13.0°C|28.0°C|
    |0|100.5|102.4|104.2|106.0|107.8|109.6|<mark>111.4</mark>|109.5|107.5|15.0°C|30.0°C|
    |-1,000|98.9|100.7|102.5|104.3|106.1|107.8|<mark>109.6</mark>|108.7|107.0|16.9°C|31.9°C|
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 10% Derate - Take-off $N_1$ Settings

    |Pressure Altitude (ft)|-30°C|-20°C|-10°C|0°C|10°C|20°C|30°C|40°C|50°C|ISA °C|ISA +15°C|
    |----------------------|-----|-----|-----|---|----|----|----|----|----|---------|------|
    |10,000|TBD|TBD|TBD|TBD|TBD|TBD|TBD|TBD|TBD|-4.8°C|10.2°C|
    |9,000|TBD|TBD|TBD|TBD|TBD|TBD|TBD|TBD|TBD|-2.8°C|12.2°C|
    |8,000|TBD|TBD|TBD|TBD|TBD|TBD|TBD|TBD|TBD|-0.8°C|14.2°C|
    |7,000|TBD|TBD|TBD|TBD|TBD|TBD|TBD|TBD|TBD|1.1°C|16.1°C|
    |6,000|97.7|99.5|101.3|103.1|104.8|<mark>105.8</mark>|105.2|104.5|TBD|3.1°C|18.1°C|
    |5,000|97.5|99.3|101.1|102.8|104.5|<mark>106.2</mark>|105.6|104.3|TBD|5.1°C|20.1°C|
    |4,000|96.8|98.6|100.4|102.1|103.8|<mark>105.5</mark>|105.4|104.2|TBD|7.1°C|22.1°C|
    |3,000|96.1|98.0|99.7|101.5|103.2|104.9|<mark>105.2</mark>|104.5|TBD|9.1°C|24.1°C|
    |2,000|96.2|98.1|99.8|101.6|103.3|105.0|<mark>105.1</mark>|104.9|TBD|11.0°C|26.0°C|
    |1,000|95.7|97.6|99.3|101.1|102.8|104.5|<mark>105.4</mark>|104.8|TBD|13.0°C|28.0°C|
    |0|95.1|97.0|98.7|100.5|102.2|103.8|<mark>105.5</mark>|104.8|TBD|15.0°C|30.0°C|
    |-1,000|94.3|96.1|97.9|99.6|101.3|103.0|<mark>104.6</mark>|104.3|TBD|16.9°C|31.9°C|
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 20% Derate - Take-off $N_1$ Settings

    |Pressure Altitude (ft)|-30°C|-20°C|-10°C|0°C|10°C|20°C|30°C|40°C|50°C|ISA °C|ISA +15°C|
    |----------------------|-----|-----|-----|---|----|----|----|----|----|---------|------|
    |10,000|94.9|96.7|98.7|100.0|<mark>101.4</mark>|101.2|101.1|100.6|100.2|-4.8°C|10.2°C|
    |9,000|94.7|96.4|98.4|99.8|<mark>101.2</mark>|101.2|101.1|100.5|99.8|-2.8°C|12.2°C|
    |8,000|94.4|96.1|98.0|99.5|100.9|<mark>101.3</mark>|101.1|100.4|99.7|-0.8°C|14.2°C|
    |7,000|94.0|95.6|97.3|99.1|100.3|<mark>101.5</mark>|101.2|100.4|99.7|1.1°C|16.1°C|
    |6,000|93.5|95.2|96.8|98.4|100.0|<mark>101.7</mark>|101.5|100.4|99.7|3.1°C|18.1°C|
    |5,000|93.2|94.9|96.4|98.2|99.8|<mark>101.5</mark>|101.3|100.3|99.5|5.1°C|20.1°C|
    |4,000|93.0|94.7|96.1|97.9|99.5|101.1|<mark>101.5|100.5|99.5|7.1°C|22.1°C|
    |3,000|92.8|94.4|95.8|97.5|99.0|100.8|<mark>101.5</mark>|100.6|99.4|9.1°C|24.1°C|
    |2,000|101.9|103.8|105.6|107.5|109.2|111.0|<mark>111.3</mark>|109.4|107.3|11.0°C|26.0°C|
    |1,000|101.2|103.1|104.9|106.8|108.5|110.3|<mark>111.4</mark>|109.5|107.4|13.0°C|28.0°C|
    |0|91.5|92.9|95.0|96.6|98.0|99.7|<mark>101.6</mark>|100.8|99.5|15.0°C|30.0°C|
    |-1,000|90.9|92.4|93.7|95.5|97.1|98.3|<mark>101.7</mark>|100.1|99.2|16.9°C|31.9°C|
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The corner temperature/$N_1$ setting has been highlighted in yellow. Given the 10°C spacing in the FCOM tables the actual
    corner temperature/$N_1$ setting often lies partly between the highlighted column and the adjacent column. See the ISA +15
    column for the exact corner temperature.

    For a given pressure altitude row all the columns to the left of and including the highlighted column are entries along the
    A to B line in figure 2 and result in the rated thrust. The columns to the right of the highlighted column are entries along the
    B to C line in figure 2, and for which we don't have actual ground truth thrust values for.

    What is very useful though with the KLM FCOM is that it also includes tables for 10% derate and 20% derate. So again in the derate
    tables for columns to the left of and including the highlighted column we have ground truth thrust values, either 90% or 80% of the
    full rated thrust. Which means that for each pressure altitude plus specific OAT we have 3 ground truth data points, each consisting
    of `(pressure altitude, OAT, N1, thrust value)`.

    Which we can use in terms of fitting a polynomial to. Ideally we would also have a couple of ground truth values for lower thrust
    settings around and above idle thrust in addition to the 100%, 90% and 80% thrust settings.
    """)
    return


@app.cell(hide_code=True)
def _(density_ratio, idle_thrust_sl_std_day, min_n1, mo):
    mo.md(rf"""
    ### Idle Thrust

    I haven't come across any ground truth data in terms of idle thrust between the EASA type certificate data sheet and the 
    KLM FCOM. So for now I'm using idle thrust data from Josh's engine file - https://github.com/Octal450/MD-11/blob/master/Engines/cf6-80c2d1f_1.xml.

    Which specifies a minimum $N_1$ value of {min_n1} for ground idle and a minimum static thrust value based on the `IdleThrust` table of
    {idle_thrust_sl_std_day:.0f} lbf for a density altitude of 0ft.

    Assuming a scale factor based on the density ratio between sea level standard day and sea level pressure altitude and an OAT specified
    in the FCOM this results in the following idle thrust values.

    |OAT (°C)|Idle Thrust (lbf)|
    |----|-----------------|
    |-30 |{idle_thrust_sl_std_day * density_ratio(0, -30):.0f}|
    |-20 |{idle_thrust_sl_std_day * density_ratio(0, -20):.0f}|
    |-10 |{idle_thrust_sl_std_day * density_ratio(0, -10):.0f}|
    |0 |{idle_thrust_sl_std_day * density_ratio(0, 0):.0f}|
    |10 |{idle_thrust_sl_std_day * density_ratio(0, 10):.0f}|
    |20 |{idle_thrust_sl_std_day * density_ratio(0, 20):.0f}|
    |30 |{idle_thrust_sl_std_day * density_ratio(0, 30):.0f}|
    |40 |{idle_thrust_sl_std_day * density_ratio(0, 40):.0f}|
    |50 |{idle_thrust_sl_std_day * density_ratio(0, 50):.0f}|
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Engine Data
    """)
    return


@app.cell
def _(density_ratio):
    # General Electric CF6-80C2D1F Data

    flat_rated_thrust = 60690  # EASA Type certificate data sheet
    max_n1 = 117.5             # EASA Type certificate data sheet
    min_n1 = 23.7              # ?? Josh <idlen1/>
    idle_thrust_sl_std_day = flat_rated_thrust * 0.0474 # ?? Josh IdleThrust table
    idle_thrust_5000ft_std_day = flat_rated_thrust * ((0.0474 + 0.0544)/2) # ?? Josh IdleThrust
    ft_to_m = 0.3048

    data = {
        0: {  # Pressure altitude
            -10: {  # OAT
                "IdleThrust": idle_thrust_sl_std_day * density_ratio(0, -10),   # ?? Josh then density scaled
                "IdleThrustN1": min_n1,    # ?? Josh
                "FullThrustN1": 104.2,     # KLM FCOM
                "Derate10N1": 98.7,        # KLM FCOM
                "Derate20N1": 95.0         # KLM FCOM
            },
            0: {  # OAT
                "IdleThrust": idle_thrust_sl_std_day * density_ratio(0, 0),   # ?? Josh then density scaled,
                "IdleThrustN1": min_n1,
                "FullThrustN1": 106.0,
                "Derate10N1": 100.5,
                "Derate20N1": 96.6        
            },
            10: {  # OAT
                "IdleThrust": idle_thrust_sl_std_day * density_ratio(0, 10),   # ?? Josh then density scaled,
                "IdleThrustN1": min_n1,
                "FullThrustN1": 107.8,
                "Derate10N1": 102.2,
                "Derate20N1": 98.0                
            },
            20: {  # OAT
                "IdleThrust": idle_thrust_sl_std_day * density_ratio(0, 20),   # ?? Josh then density scaled,
                "IdleThrustN1": min_n1,
                "FullThrustN1": 109.6,
                "Derate10N1": 103.8,
                "Derate20N1": 99.7          
            },
            30: {  # OAT
                "IdleThrust": idle_thrust_sl_std_day * density_ratio(0, 30),   # ?? Josh then density scaled,
                "IdleThrustN1": min_n1,
                "FullThrustN1": 111.4,
                "Derate10N1": 105.5,
                "Derate20N1": 101.6                  
            }
        },
        5000: {  # Pressure altitude
            -10: {  # OAT
                "IdleThrust": idle_thrust_5000ft_std_day * density_ratio(5000*ft_to_m, -10),   # ?? Josh then density scaled
                "IdleThrustN1": min_n1,    # ?? Josh
                "FullThrustN1": 107.9,     # KLM FCOM
                "Derate10N1": 101.1,       # KLM FCOM
                "Derate20N1": 96.4         # KLM FCOM
            },
            0: {  # OAT
                "IdleThrust": idle_thrust_5000ft_std_day * density_ratio(5000*ft_to_m, 0),   # ?? Josh then density scaled,
                "IdleThrustN1": min_n1,
                "FullThrustN1": 109.6,
                "Derate10N1": 102.8,
                "Derate20N1": 98.2        
            },
            10: {  # OAT
                "IdleThrust": idle_thrust_5000ft_std_day * density_ratio(5000*ft_to_m, 10),   # ?? Josh then density scaled,
                "IdleThrustN1": min_n1,
                "FullThrustN1": 111.4,
                "Derate10N1": 104.5,
                "Derate20N1": 99.8                
            },
            20: {  # OAT
                "IdleThrust": idle_thrust_5000ft_std_day * density_ratio(5000*ft_to_m, 20),   # ?? Josh then density scaled,
                "IdleThrustN1": min_n1,
                "FullThrustN1": 113.2,
                "Derate10N1": 106.2,
                "Derate20N1": 101.5          
            }
        }
    }
    return data, flat_rated_thrust, idle_thrust_sl_std_day, max_n1, min_n1


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    ### Quadratic Polynomial Fit

    We'll use Numpy's polynomial fit routine to fit a quadratic polynomial for a given pressure altitude and a given ambient
    OAT. Four data points are used for the polynomial fit, the 3 ground truth values for full thrust, 10% derate and 20% derate and
    the fourth data point being the idle thrust data point that we have calculated, i.e. which we don't currently have ground truth
    data for.

    The following table shows the polynomial fits for sea level.

    **Sea Level**
    """)
    return


@app.cell
def _(data, fits, fits_table, flat_rated_thrust):
    # Polynomial fits for sea-level for each supplied OAT
    fits(flat_rated_thrust, data[0])
    fits_table(data[0])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **5,000ft Pressure Altitude**
    """)
    return


@app.cell
def _(data, fits, fits_table, flat_rated_thrust):
    # Polynomial fits for 5,000ft pressure altitude for each supplied OAT
    fits(flat_rated_thrust, data[5000])
    fits_table(data[5000])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Comparision of the accuracy of the quadratic polynomial fit to the ground truth data we have for rated thrust,
    10% derate and 20% derate.

    **Sea Level**
    """)
    return


@app.cell
def _(accuracy, data, flat_rated_thrust):
    # Accuracy table for sea-level
    accuracy(flat_rated_thrust, data[0])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **5,000ft Pressure Altitude**
    """)
    return


@app.cell
def _(accuracy, data, flat_rated_thrust):
    # Accuracy table for 5,000ft pressure altitude
    accuracy(flat_rated_thrust, data[5000])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Some plots of the fitted polynomials compared to the ground truth data points plus the calculated idle thrust
    data points. Black scatter points are ground truth data points, red scatter points are calculated data points.

    **Sea Level**
    """)
    return


@app.cell
def _(data, flat_rated_thrust, max_n1, min_n1, plot):
    plot('Sea-level', flat_rated_thrust, min_n1, max_n1, (0, 120), (0, 70000), data[0])
    return


@app.cell
def _(data, flat_rated_thrust, max_n1, min_n1, plot):
    plot('Sea-level', flat_rated_thrust, min_n1, max_n1, (90, 120), (45000, 70000), data[0])
    return


@app.cell
def _(data, flat_rated_thrust, max_n1, min_n1, plot):
    plot('Sea-level', flat_rated_thrust, min_n1, max_n1, (15, 30), (2000, 5000), data[0])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **5,000ft Pressure Altitude**
    """)
    return


@app.cell
def _(data, flat_rated_thrust, max_n1, min_n1, plot):
    plot('5,000ft', flat_rated_thrust, min_n1, max_n1, (0, 120), (0, 70000), data[5000])
    return


@app.cell
def _(data, flat_rated_thrust, max_n1, min_n1, plot):
    plot('5,000ft', flat_rated_thrust, min_n1, max_n1, (90, 120), (45000, 70000), data[5000])
    return


@app.cell
def _(data, flat_rated_thrust, max_n1, min_n1, plot):
    plot('5,000ft', flat_rated_thrust, min_n1, max_n1, (15, 30), (2000, 5000), data[5000])
    return


@app.cell(hide_code=True)
def _(data, density_ratio, flat_rated_thrust, mo):
    mo.md(rf"""
    ### Post Rated Temperature Corner

    Unfortunately we don't have ground truth data for the thrust produced after the rated temperature point, we only
    have the $N_1$ value for the particular OAT in the FCOM. So we know how $N_1$ varies along the B to C line in
    figure 2, but we don't know exactly what the thrust values are along the B to C line.

    For example for the sea-level pressure altitude case we have:

    |Pressure Altitude (ft)|-30°C|-20°C|-10°C|0°C|10°C|20°C|30°C|40°C|50°C|ISA °C|ISA +15°C|
    |----------------------|-----|-----|-----|---|----|----|----|----|----|---------|------|
    |0|100.5|102.4|104.2|106.0|107.8|109.6|<mark>111.4</mark>|109.5|107.5|15.0°C|30.0°C|

    So my thinking is that for these post rated temperature corner cases that we take the $N_1$ value listed in the FCOM,
    e.g. 109.5 for an OAT of 40°C, and lookup up the thrust generated for that $N_1$ value using the polynomial we
    have for the corner temperature entry, i.e. 30°C in this case. Then reduce the thrust value based on the the 
    density ratio between 30°C and 40°C.

    The density ratio is {density_ratio(0, 40)/density_ratio(0, 30):.3f} between 40°C and 30°C at sea-level.

    |OAT (°C)|$N_1$|Thrust (lbf)|
    |--------|-----|------------|
    |30|111.4|{flat_rated_thrust}|
    |30|109.5|{data[0][30]['Poly'](109.5):.0f}|
    |40|109.5|{data[0][30]['Poly'](109.5) * density_ratio(0, 40)/density_ratio(0, 30):.0f}|

    Then apply the same logic for the 10% and 20% derate data, then finally perform a polynomial fit to these post
    rated temperature corner calculated values.
    """)
    return


@app.cell(hide_code=True)
def _(density_table, mo):
    mo.md(rf"""
    ## Air Density

    Air density in $kg . m^{{-3}}$ covering the range of pressure altitudes and OATs in the FCOM.

    {density_table()}

    Some comparisons of the same air density across different pressure altitudes producing the same flat
    rated thrust taken from the full take-off FCOM table and how $N_1$ varies for the same air density.

    Very close to a 1% drop in $N_1$ per 10°C drop in OAT.

    |Altitude (ft)|OAT (°C)|Density $(kg . m^{{-3}})$|$N_1$|
    |-------------|--------|-------------------------|-----|
    |3000|-10|1.202|106.4|
    |2000|0|1.202|107.5|
    |1000|10|1.202|108.5|

    |Altitude (ft)|OAT (°C)|Density $(kg . m^{{-3}})$|$N_1$|
    |-------------|--------|-------------------------|-----|
    |6000|-20|1.117|106.8|
    |5000|-10|1.116|107.9|
    |4000|0|1.116|108.9|
    |3000|10|1.117|110.0|

    |Altitude (ft)|OAT (°C)|Density $(kg . m^{{-3}})$|$N_1$|
    |-------------|--------|-------------------------|-----|
    |7000|-20|1.076|107.7|
    |6000|-10|1.075|108.6|
    |5000|0|1.075|109.6|
    |4000|10|1.077|110.7|
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## References

    - [KLM MD-11 FCOM Volume 4](https://www.scribd.com/document/756432113/Md11-Flight-Crew-Operating-Manual-Vol-4-Rev-55-Klm)
    - [EASA Type Certificate Data Sheet - General Electric CF6-80 Series](https://www.easa.europa.eu/en/downloads/136365/en)
    - [OWNER’S & OPERATOR’S GUIDE:
    CF6-80C2 SERIES](https://www.aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/CF6-80C2/ISSUE%2048-CF6-80C2%20GUIDE.pdf)
    - [Lufthansa CFM56 Engine Training Manual](https://www.metabunk.org/attachments/docslide-us_a-320-engine-pdf.16733/)
    - [JSBSim Discussion - FGTurbine Corrections](https://github.com/JSBSim-Team/jsbsim/issues/1249)
    - [Wikipedia - Flat rated](https://en.wikipedia.org/wiki/Flat_rated)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Snippets

    From Lufthansa CFM56 engine training manual, pg 190

    > IDLE CONTROL
    >
    > Minimum idle ( 58,8 % N2 ) is corrected for ambient temp >30°C
    >
    > Then the N2 will increase.
    >
    > The minimum idle should never be below 58,3% N2

    So it seems that idle thrust can also be flat rated.

    > Engines are typically flat rated for a range of equivalent sea level temperatures, such as ISA+15°C and below.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Code
    """)
    return


@app.cell
def _(fit):
    # Calculate quadratic polynomial fit for each OAT data entry
    def fits(flat_rated_thrust, data):
        for oat in data.keys():
            data[oat]['Poly'] = fit(flat_rated_thrust, data[oat])

    return (fits,)


@app.cell
def _(Polynomial):
    # Calculate quadratic polynomial fit for a given OAT entry
    def fit(flat_rated_thrust, data):
        n1s = [ data['IdleThrustN1'], data['Derate20N1'], data['Derate10N1'], data['FullThrustN1'] ]
        thrusts = [ data['IdleThrust'], flat_rated_thrust*0.8, flat_rated_thrust*0.9, flat_rated_thrust ]

        return Polynomial.fit(n1s, thrusts, deg=2)

    return (fit,)


@app.cell
def _(mo):
    # Generate markdown table showing polynomial coefficients for each fitted quadratic polynomial
    def fits_table(data):
        table = "|OAT (°C)|Quadratic Fit|\n"
        table += "|---|---|\n"
        for oat in data.keys():
            coeffs = data[oat]['Poly'].convert().coef
            poly = f"${coeffs[2]:.3f} N_1^2 "
            poly += f"{coeff_sign(coeffs[1])} {coeffs[1]:.3f} N_1 "
            poly += f"{coeff_sign(coeffs[0])} {coeffs[0]:.3f}$"
            table += f"|{oat}|{poly}|\n"

        return mo.md(table)

    return (fits_table,)


@app.function
# Utility function used for building the display of polynomial coefficients
def coeff_sign(val):
    if val < 0:
        return ''
    return '+'


@app.cell
def _(mo):
    # Generate markdown table showing accuracy of polynomial fit against known ground truth data points
    def accuracy(flat_rated_thrust, data):
        table = "|OAT (°C)|FT|Poly|% Diff|10% DR|Poly|% Diff|20% DR|Poly|% Diff|\n"
        table += "|---|---|---|---|---|---|---|---|---|---|\n"
        for oat in data.keys():
            table += f"|{oat}|"

            polyFT = data[oat]['Poly'](data[oat]['FullThrustN1'])
            FTPerc = ((polyFT - flat_rated_thrust)/flat_rated_thrust)*100
            table += f"{flat_rated_thrust}|{polyFT:.0f}|{FTPerc:.2f}|"

            polyDR10 = data[oat]['Poly'](data[oat]['Derate10N1'])
            DR10Perc = ((polyDR10 - flat_rated_thrust*0.9)/(flat_rated_thrust*0.9))*100
            table += f"{flat_rated_thrust*0.9:.0f}|{polyDR10:.0f}|{DR10Perc:.2f}|"

            polyDR20 = data[oat]['Poly'](data[oat]['Derate20N1'])
            DR20Perc = ((polyDR20 - flat_rated_thrust*0.8)/(flat_rated_thrust*0.8))*100
            table += f"{flat_rated_thrust*0.8:.0f}|{polyDR20:.0f}|{DR20Perc:.2f}|"

            table += "\n"

        return mo.md(table)

    return (accuracy,)


@app.cell
def _(ISAtmosphere):
    # Return density ratio for a given pressure altitude's ISA standard day OAT and a specified OAT
    def density_ratio(pressure_altitude, OAT):
        isa = ISAtmosphere()
        # Retrieve ISA standard day temp and density
        _, density, temp, _ = isa.state(pressure_altitude)
        # Retrieve density for same pressure altitude but ISA+delta_temp
        delta_temp = (OAT + 273.15) - temp
        _, oat_density, _, _ = isa.state(pressure_altitude, delta_temp)
        return oat_density / density

    return (density_ratio,)


@app.cell
def _(ISAtmosphere):
    # Return density for a given pressure altitude and OAT
    def density(pressure_altitude, OAT):
        isa = ISAtmosphere()
        # Retrieve ISA standard day temp and density
        _, density, temp, _ = isa.state(pressure_altitude)
        # Retrieve density for same pressure altitude but ISA+delta_temp
        delta_temp = (OAT + 273.15) - temp
        _, oat_density, _, _ = isa.state(pressure_altitude, delta_temp)
        return oat_density   

    return (density,)


@app.cell
def _(density, mo):
    # Generate table of air density
    def density_table():
        table = "|Altitude (ft)|-30°C|-20°C|-10°C|0°C|10°C|20°C|30°C|40°C|50°C|\n"
        table += "|---|---|---|---|---|---|---|---|---|---|\n"
        for alt in range(10000, -1, -1000):
            table += f"|{alt}"
            for oat in range(-30, 51, 10):
                table += f"|{density(alt*0.3048, oat):.3f}"
            table += "|\n"

        return mo.md(table)

    return (density_table,)


@app.cell
def _(np, plt):
    # Plot polynomials relative to ground truth data points
    def plot(title, rated_thrust, n1min, n1max, n1range, thrust_range, data):
        plt.figure()

        for oat in data.keys():
            n1s = np.linspace(n1range[0], n1range[1], 120)
            thrusts = data[oat]["Poly"](n1s)
            plt.plot(n1s, thrusts, label=f'{oat}°C')

            plt.scatter(data[oat]['FullThrustN1'], rated_thrust, color='black', s=20)
            plt.scatter(data[oat]['Derate10N1'], rated_thrust*0.9, color='black', s=20)
            plt.scatter(data[oat]['Derate20N1'], rated_thrust*0.8, color='black', s=20)
            plt.scatter(data[oat]['IdleThrustN1'], data[oat]['IdleThrust'], color='red', s=20)       

        plt.xlim(n1range[0], n1range[1])
        plt.ylim(thrust_range[0], thrust_range[1])

        plt.axhline(y=rated_thrust, color='grey', linestyle='--')
        plt.axvline(x=n1max, color='grey', linestyle='--')
        plt.axvline(x=n1min, color='grey', linestyle='--')

        plt.xlabel('$N_1$')
        plt.ylabel('Thrust (lbf)')
        plt.title(title)
        plt.legend()
        plt.show()

    return (plot,)


@app.cell
def _(density_ratio):
    density_ratio(0, 30)/density_ratio(0, 40)
    return


@app.cell
def _():
    import marimo as mo
    import numpy as np
    from numpy.polynomial import Polynomial
    import matplotlib.pyplot as plt
    from ISA import ISAtmosphere

    return ISAtmosphere, Polynomial, mo, np, plt


if __name__ == "__main__":
    app.run()
