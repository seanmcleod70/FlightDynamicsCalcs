import marimo

__generated_with = "0.23.15"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # A-4 - Skyhawk Roll Performance

    From a Linkedin post by Elliot Seguin - https://www.linkedin.com/posts/elliot-seguin-ba2a6434_testpilot-fly-aviation-ugcPost-6887428405525139457-o5co/

    > The legendary roll rate of the A-4, is it really that fast? I was told in engineering school an A-4 rolled at 700 degrees per second, roughly twice the roll rate of an F-16. When the opportunity came up to evaluate the A-4 I became pretty focused on this data point.

    >Talking to the owner, the manual says 720 deg/sec and limits the pilot to one full deflection roll due to roll yaw coupling. Reading online there was speculation that the 720 number had been a misprint in an old A-4 manual and in fact the number was 270 deg per sec. Every A-4 pilot I talked to was quick to compliment the roll rate but no one seemed to have real data. Then we went flying.

    >The flight was about demonstrating flatline speed so the maneuvering was extra, but we did some rolls. I don’t know that we ever did full deflection rolls but in the videos show you can see a lot of deflection. The video shows a “fast” roll in each direction (speed ~400 KIAS).

    >We topped out on this flight at 500 Knots, ~100 knots faster than this roll. The airplane is capable of but more speed and likely more deflection, based on that I think 700 deg/s is a real number. What do you think?

    From Gordon McClymont's comment on the post.

    >So I dug out the final report…The rapid roll test we performed was at 15K/350KIAS/1G/Full stick in 1/4 sec for 360 deg of roll (with empty drop tanks). For Left roll it was 1.68 secs and Right was 1.56 secs. These numbers are similar to your clip. Without taking into account the roll rate acceleration that equates to 230 deg/s. Being generous we could maybe assume a 270 deg/s steady state roll rate.

    >I agree that at a higher speed and with the drop tanks removed the steady state roll rate may well be increased-but no where near 700 deg/s. I agree 100% with Murcat that these roll rates are most impractical-if not impossible. As with all legendary jet fighters around the world-the tales get taller with the years! The Scooter rolled pretty fast-but not that fast!

    15,000ft 350KIAS Mach 0.69 u0 = 221.604 m/s
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    ## A-4D Aerodynamic Data

    Aerodynamic data for the A-4D Skyhawk from [AIRCRAFT STABILITY AND CONTROL DATA By Gary L. Teper April 1969 NASA report](https://www.robertheffley.com/docs/Data/Teper--NASA_CR-96008.pdf]).

    {mo.image("public/A4RollRate/A4Data1.png")}

    {mo.image("public/A4RollRate/A4Data2.png")}

    {mo.image("public/A4RollRate/A4Data3.png")}
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Steady State Roll Rate Calculation

    ### Pure Rolling Motion

    $$
    \begin{align}
    \large L_p &= C_{lp} \frac{b}{2u_0} \frac{QSb}{I_x} \\ \nonumber
    \\
    \large L_{\delta a} &= C_{l \delta a} \frac{QSb}{I_x} \\ \nonumber
    \\
    \large \tau &= -\frac{1}{L_p} \\ \nonumber
    \\
    \large p(t) &= -\frac{L_{\delta a}}{L_p} (1 - e^{-t/\tau}) \Delta \delta_a \\ \nonumber
    \\
    \large p_{ss} &= -\frac{L_{\delta a}}{L_p} \Delta \delta_a \\ \nonumber
    \\
    \large p_{ss} &= -\frac{2u_0}{b} \frac{C_{l \delta a}}{C_{lp}} \Delta \delta_a \\ \nonumber
    \\
    \end{align}
    $$

    $b$ - Wingspan.

    $S$ - Reference area, wing area.

    $u_0$ - True airspeed.

    $Q$ - Dynamic pressure = $\frac{1}{2}\rho{u_0}^2$.

    $I_x$ - Moment of inertia around the x-axis.

    $\Delta \delta_a$ - Aileron deflection angle.

    $L_p$ - Roll moment derivative due to roll rate $p$. Roll damping.

    $L_{\delta a}$ - Roll moment derivative due to aileron deflection. Aileron control power.

    $\tau$ - Time constant, roll constant.

    $p(t)$ - Roll rate as a function of time.

    $p_{ss}$ - Steady state roll rate.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Geometry and Moment of Inertia
    """)
    return


@app.cell
def _():
    S = 24.2       # m^2
    b = 8.4        # m
    Ix = 10659     # kgm^2

    # Max aileron deflection 
    # TODO Need to determine what the max is for the A-4
    # For now, 22.5 degrees matches Gordon's data of 360 deg roll in 1.56s 
    da = 22.5 * 0.017453  # rad
    return Ix, S, b, da


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Calculation Functions
    """)
    return


@app.cell
def _(Ix, S, b):
    def rollTimeConstant(rho, u0, clp):
        Q = 0.5 * rho * u0**2
        L_p = clp * (b/(2*u0)) * ((Q*S*b)/Ix)
        return -1/L_p

    return (rollTimeConstant,)


@app.cell
def _(b):
    def pss(u0, clda, clp, da):
        return -((2*u0)/b) * (clda/clp) * da

    return (pss,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Function to plot roll rate and roll angle versus time
    """)
    return


@app.cell
def _(da, np, plt, pss, rollTimeConstant):
    def plotRollRateRollAngleVsTime(rho, u0, Cl_p, Cl_da):
        timeConstant = rollTimeConstant(rho, u0, Cl_p)
        steadyStateRollRate = pss(u0, Cl_da, Cl_p, da)

        rollRate = []
        rollAngle = []
        time = []

        currentRollAngle = 0

        dt = 0.01

        for t in np.arange(0, 5, dt):
            p = steadyStateRollRate * (1 - np.e**(-t/timeConstant))
            rollRate.append(p * 57.29578)
            currentRollAngle += p * 57.29578 * dt
            rollAngle.append(currentRollAngle)
            time.append(t)

        plt.figure()
        plt.plot(time, rollRate)
        plt.axvline(timeConstant, color='r')
        plt.xlabel("Time (s)", fontsize=15)
        plt.ylabel("Roll Rate (deg/s)", fontsize=15)
        plt.title("Roll Rate vs Time", fontsize=15)
        plt.show()

        plt.figure()
        plt.plot(time, rollAngle)
        plt.axhline(360, color='r')
        plt.xlabel("Time (s)", fontsize=15)
        plt.ylabel("Roll Angle (deg)", fontsize=15)
        plt.title("Roll Angle vs Time", fontsize=15)
        plt.show()

    return (plotRollRateRollAngleVsTime,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Test 1 - 350KIAS 15kft
    """)
    return


@app.cell
def _(NamedTuple):
    class Data350KIAS15kft(NamedTuple):
        # Coefficients for Mach 0.69 (350KIAS @ 15kft)
        Cl_p = -0.27   # per rad
        Cl_da = 0.077  # per rad

        # Air data for Mach 0.69 (350KIAS @ 15kft)
        rho = 0.77109  # kg/m^3
        u0 = 221.604   # m/s

    t1 = Data350KIAS15kft()
    return (t1,)


@app.cell
def _(rollTimeConstant, t1):
    print(f'Roll time constant: {rollTimeConstant(t1.rho, t1.u0, t1.Cl_p):.2f}s')
    return


@app.cell
def _(da, pss, t1):
    print(f'Steady state roll rate: {pss(t1.u0, t1.Cl_da, t1.Cl_p, da) * 57.29578:.2f} deg/s')
    return


@app.cell
def _(plotRollRateRollAngleVsTime, t1):
    plotRollRateRollAngleVsTime(t1.rho, t1.u0, t1.Cl_p, t1.Cl_da)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Test 2 - 450KIAS 15kft

    Note the changes in $C_{l_p}$ and $C_{l \delta_a}$ at Mach 0.87.
    """)
    return


@app.cell
def _(NamedTuple):
    class Data450KIAS15kft(NamedTuple):
        # Coefficients for Mach 0.87 (450KIAS @ 15kft)
        Cl_p = -0.28   # per rad
        Cl_da = 0.065  # per rad

        # Air data for Mach 0.87 (450KIAS @ 15kft)
        rho = 0.77109  # kg/m^3
        u0 = 281.402   # m/s

    t2 = Data450KIAS15kft()
    return (t2,)


@app.cell
def _(rollTimeConstant, t2):
    print(f'Roll time constant: {rollTimeConstant(t2.rho, t2.u0, t2.Cl_p):.2f}s')
    return


@app.cell
def _(da, pss, t2):
    print(f'Steady state roll rate: {pss(t2.u0, t2.Cl_da, t2.Cl_p, da) * 57.29578:.2f} deg/s')
    return


@app.cell
def _(plotRollRateRollAngleVsTime, t2):
    plotRollRateRollAngleVsTime(t2.rho, t2.u0, t2.Cl_p, t2.Cl_da)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Integrating Roll Rate

    $\Large p(t) = -\frac{L_{\delta a}}{L_p} (1 - e^{-t/\tau}) \Delta \delta_a$

    $\Large \int_{0}^{t}-\frac{L_{\delta a}}{L_p} (1 - e^{-t/\tau}) \Delta \delta_a dt$

    Antiderivate $F(t)$

    $\Large F(t) = -\frac{L_{\delta a}}{L_p}\left(\tau e^{-t/\tau}+t\right) \Delta \delta_a$

    $\Large F(t) = p_{ss}\left(\tau e^{-t/\tau}+t\right)$

    Definite integral from $a$ to $b$ is antiderivatives $F(b) - F(a)$
    """)
    return


@app.cell
def _(np):
    # Figures for Gordon's 350KIAS 15kft, 1.56s to roll through 360 deg
    _t = 1.56
    _tau = 0.5411978780018623
    _pss = 338.55599519673757 / 57.29578  # rad

    # Anti-derivative F(t)
    def F(t):
        return _pss * (_tau * np.e**(-t/_tau) + t)

    # Calculate definite integral from 0 to 1.56
    rollAngle = (F(1.56) - F(0)) * 57.29578  # deg

    print(f'Roll angle after 1.56s = {rollAngle:.2f} deg')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## JSBSim Roll Test

    Making use of JSBSim to perform a roll test to compare with Gordon McClymont's recorded figures at the
    conditions and procedure he mentioned:

    > 15K/350KIAS/1G/Full stick in 1/4 sec

    The A-4 flight dynamics model (FDM) that is included with JSBSim by default was tweaked to match the NASA data in terms
    of $C_{l_{p}}$ and $C_{l_{\delta a}}$ for these flight conditions.

    ```xml
        <function name="aero/coefficient/Clp">
           <description>Roll_moment_due_to_roll_rate</description>
           <product>
               <property>aero/qbar-psf</property>
               <property>metrics/Sw-sqft</property>
               <property>metrics/bw-ft</property>
               <property>aero/bi2vel</property>
               <property>velocities/p-aero-rad_sec</property>
               <value>-0.27</value>
           </product>
        </function>

        <function name="aero/coefficient/Clda">
           <description>Roll_moment_due_to_aileron</description>
           <product>
              <property>aero/qbar-psf</property>
              <property>metrics/Sw-sqft</property>
              <property>metrics/bw-ft</property>
              <property>fcs/left-aileron-pos-rad</property>
              <value>0.077</value>
           </product>
        </function>
    ```

    The maximum aileron deflection angle was also tweaked to match the value used above in the roll performance
    analysis, i.e. 22.5 deg.

    ```xml
       <aerosurface_scale name="Left Aileron Control">
          <input>fcs/roll-trim-sum</input>
          <range>
            <min> -0.39 </min>
            <max>  0.39 </max>
          </range>
          <output>fcs/left-aileron-pos-rad</output>
       </aerosurface_scale>

       <aerosurface_scale name="Right Aileron Control">
          <input>fcs/roll-trim-sum</input>
          <range>
            <min> -0.39 </min>
            <max>  0.39 </max>
          </range>
          <output>fcs/right-aileron-pos-rad</output>
       </aerosurface_scale>
    ```

    JSBSim was used to trim the aicraft for level 1G flight at 15,000ft at 350KIAS standard ISA day and
    then a maximum aileron input was entered over a period of 1/4 sec.
    """)
    return


@app.cell
def _(jsbsim, math, plt):
    # --- Configuration Section ---
    # Global variables that must be modified to match your particular need
    # The aircraft name
    # Note - It should match the exact spelling of the model file
    AIRCRAFT_NAME="A4"

    # --- JSBSim Initialization ---
    # These lines initialize the flight dynamics model.

    # Avoid flooding the console with log messages
    jsbsim.FGJSBBase().debug_lvl = 0

    # Create a flight dynamics model (FDM) instance.
    #fdm = jsbsim.FGFDMExec(PATH_TO_JSBSIM_FILES)
    fdm = jsbsim.FGFDMExec(None)

    # Load the aircraft model
    fdm.load_model(AIRCRAFT_NAME)

    # Set engines running
    fdm['propulsion/set-running'] = -1


    # --- Simulation Parameters ---
    # These lines set the simulation parameters.

    # Set alpha range for trim solutions
    fdm['aero/alpha-max-rad'] = math.radians(12)   # Maximum angle of attack in radians.
    fdm['aero/alpha-min-rad'] = math.radians(-4.0) # Minimum angle of attack in radians.

    # Get the simulation time step (delta time).
    dt = fdm.get_delta_t()

    # Max control deflection
    aileronMax = 1   # Maximum normarized aileron command (-1~1)

    # Number of seconds for control surface to reach max deflection
    risetime = 0.25

    # Calculate the increment (change) in control surface deflection command per time step.
    diAileron = aileronMax / (risetime/dt)

    # --- Data Storage ---
    # This section initializes lists to record simulation data.
    times = []
    ailerons = []   # List to record the aileron control surface deflection.
    rollrates = []  # List to record the roll rate at each time step.
    bankAngle = []  # List to record the bank angle at each step.

    # --- Simulation Initialization ---
    # This line initializes the flight dynamics model.

    # Initial conditions
    fdm['ic/h-sl-ft'] = 15000 # Altitude above sea level (ft)
    fdm['ic/vc-kts'] = 350    # Calibrated airspeed CAS (kts)
    fdm['ic/gamma-deg'] = 0   # Flight path angle (deg)

    # Initialize the aircraft with initial conditions
    fdm.run_ic()

    # Attempt to trim the aircraft.
    try:
        # 1 means straight flight by using all changeable control variables.
        fdm['simulation/do_simple_trim'] = 1

    except jsbsim.TrimFailureError:
        print("Trim failed, continuing in an untrimmed state.")
        pass  # Ignore trim failure

    # --- Simulation Loop ---
    # This is the main simulation loop that runs the simulation for a specified duration.

    # Time to run for in seconds.
    run_period = 5

    for i in range(int(run_period/dt)):
        # Advance the simulation by one time step.
        fdm.run()

        # Record the simulation data.
        times.append(fdm.get_sim_time())
        ailerons.append(fdm['fcs/aileron-cmd-norm'])
        bankAngle.append(fdm['attitude/phi-deg'])
        rollrates.append(math.degrees(fdm['velocities/p-rad_sec']))

        # Control Surface Update
        aileronCmd = fdm['fcs/aileron-cmd-norm']

        # Increment the aileron command if it's less than the maximum.
        if aileronCmd < aileronMax:
            aileronCmd += diAileron
            fdm['fcs/aileron-cmd-norm'] = min(aileronCmd, 1)


    # --- Plot Results ---
    # This section plots the simulation results.

    plt.rcParams["figure.figsize"] = (12, 8) # Set the figure size.
    fig, ax1 = plt.subplots()

    # Plot the beta data on the primary y-axis.
    ax1.set_xlabel('Time (s)')
    ax1.set_ylabel('Roll rate (deg/s)')
    line1 = ax1.plot(times, rollrates, label='Roll Rate', color='red')

    # Create a secondary y-axis for the control surface positions.
    ax2 = ax1.twinx()

    # Plot the aileron command on the secondary y-axis.
    ax2.set_ylabel('Inceptor Position')
    line2 = ax2.plot(times, ailerons, label='Aileron')

    # Add a legend to the plot.
    ax1.legend(handles=line1+line2, loc=4)

    # Set the title of the plot.
    plt.title('A4 Roll Rate')

    # Display the plot.
    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Summary

    Using the NASA stability and control data for the A-4D the calculated steady state roll rate is 338 deg/s which
    is roughly in line with Gordon McClymont's recorded data for 15,000ft and 350KIAS. So less than half than the claimed
    720 deg/s.

    Using JSBSim to simulate the roll for the same conditions and using NASA's stability and control data results in a
    slightly lower steady state roll rate around 300 deg/s.

    Increasing the airspeed from 350KIAS to 450KIAS only results in a marginal increase in the calculated steady state
    roll rate from 338 deg/s to 350 deg/s.

    Unless there is a significant error in the supplied NASA data I'd be inclined to agree with Gordon's sentiment.

    > As with all legendary jet fighters around the world-the tales get taller with the years! The Scooter rolled pretty fast-but not that fast!
    """)
    return


@app.cell
def _():
    import marimo as mo
    from typing import NamedTuple
    import numpy as np
    import matplotlib.pyplot as plt
    import math
    import jsbsim

    return NamedTuple, jsbsim, math, mo, np, plt


if __name__ == "__main__":
    app.run()
