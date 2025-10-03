import pandas as pd
import matplotlib.pyplot as plt

# --- Model functions ---
T_stc = 25.0
temp_coeff = -0.004

def temp_loss_fraction(roof_temp, temp_coeff=temp_coeff, T_ref=T_stc):
    deltaT = roof_temp - T_ref
    return 1.0 + temp_coeff * deltaT

def monofacial_eff(roof_temp, albedo, mono_reflect_factor=0.02):
    return temp_loss_fraction(roof_temp) * (1.0 + mono_reflect_factor * albedo)

def bifacial_eff(roof_temp, albedo, bifaciality=0.7, view_factor=0.5):
    return temp_loss_fraction(roof_temp) * (1.0 + bifaciality * albedo * view_factor)

# --- Example run ---
if __name__ == "__main__":
    T_black, albedo_black = 78, 0.05
    T_cool, albedo_cool = 48, 0.45

    mono_black = monofacial_eff(T_black, albedo_black)
    mono_cool = monofacial_eff(T_cool, albedo_cool)
    bi_black = bifacial_eff(T_black, albedo_black)
    bi_cool = bifacial_eff(T_cool, albedo_cool)

    print("Monofacial: Black roof =", round(mono_black*100,2), "%, Cool roof =", round(mono_cool*100,2), "%")
    print("Bifacial:   Black roof =", round(bi_black*100,2), "%, Cool roof =", round(bi_cool*100,2), "%")

    df = pd.DataFrame({
        "Module": ["Monofacial", "Bifacial"],
        "Black roof (78°C)": [mono_black*100, bi_black*100],
        "Cool roof (48°C)": [mono_cool*100, bi_cool*100]
    })

    df.plot(kind="bar", x="Module", rot=0, title="PV Efficiency: Black vs Cool Roof")
    plt.ylabel("Relative Efficiency (% of STC)")
    plt.tight_layout()
    plt.savefig("comparison.png")
    plt.show()
