####################
## Author: RF Seeker/Het Pranav Trivedi (KJ5BEI)
## Find me: https://www.linkedin.com/company/rf-seeker/
## This code is designed to demonstrate advantage of differential signalling
## related to noise. Noisy (common mode noise) plus and minus sine waves are generated
## and subtracted this creates a noise free sine wave 
## If this code helps you then, cheers!
####################

####################
## First thing to do is to import libraries
## Import Libraries begins. Block 1 begins

import os # OS library does OS related manipulation tasks

import numpy as np # Used for creating arrays and mathematical computations

import matplotlib.pyplot as plt # Used for plotting

## Done importing libraries, ready to start with code. Block 1 ends
####################

####################
## Next find out where the script is located for sanity check and verification
## Block 2 begins

current_directory = os.getcwd()
print(current_directory) # For debug

## Found the directory. Block 2 ends
####################

####################
## Setup necessary variables for simulation
## Block 3 begins

amplitude = 1.0 # Amplitude for the square wave
centre_frequency = 1e6 # Centre frequency of the square wave
total_time_steps = np.linspace(0,5e-6,500) # Time steps for wave generation

## Variables are set. Block 3 ends
####################
 
####################
## Create differential noisy and noise free sine wave
## Block 4 begins

sine_wave_plus = (np.sin(2*np.pi*centre_frequency*total_time_steps))/2 # Positve sine wave. Half of differential signal
noise = np.random.normal(0, 0.2, len(total_time_steps)) # This command generates lenght of tota_time_steps pseudo random values which follow Gaussian (Normal) distribution withbin range of 0 to 0.2! 
noisy_sine_wave_plus = noise + sine_wave_plus # Noisy positve sine wave
sine_wave_minus = -(np.sin(2*np.pi*centre_frequency*total_time_steps))/2 # Negative sine wave (180 degree phase offset). Half of differential signal
noisy_sine_wave_minus = noise + sine_wave_minus  # Noisy negative sine wave
noise_free_sine_wave =  noisy_sine_wave_plus - noisy_sine_wave_minus # Subtraction is how we take the output and get a noise free wave

## Required waves are generated. Block 4 ends
####################

####################
## Plot the time domain waves
## Block 5 begins

fig, ax = plt.subplots(5, 1, figsize=(8, 12)) # Plots will have 5 rows and 1 column. 8 inches wide, 12 inches tall
ax[0].plot(sine_wave_plus, label='Sine wave plus', color='orange')
ax[0].set_title('Sine wave plus') # set_title needs to be used as a method with axis object
ax[0].set_xlabel('Time (seconds)') # set_xlabel needs to be used as a method with axis object
ax[0].set_ylabel('Amplitude') # set_ylabel needs to be used as a method with axis object
ax[0].grid(True)
ax[0].legend()

ax[1].plot(noisy_sine_wave_plus, label='Noisy sine wave plus', color='orange')
ax[1].set_title('Noisy sine wave plus')
ax[1].set_xlabel('Time (seconds)')
ax[1].set_ylabel('Amplitude')
ax[1].grid(True)
ax[1].legend()

ax[2].plot(sine_wave_minus, label='Sine wave minus')
ax[2].set_title('Sine wave minus')
ax[2].set_xlabel('Time (seconds)')
ax[2].set_ylabel('Amplitude')
ax[2].grid(True)
ax[2].legend()

ax[3].plot(noisy_sine_wave_minus, label='Noisy sine wave minus')
ax[3].set_title('Noisy sine wave minus')
ax[3].set_xlabel('Time (seconds)')
ax[3].set_ylabel('Amplitude')
ax[3].grid(True)
ax[3].legend()

ax[4].plot(noise_free_sine_wave, label='Noisy free sine wave', color='green')
ax[4].set_title('Noisy free sine wave')
ax[4].set_xlabel('Time (seconds)')
ax[4].set_ylabel('Amplitude')
ax[4].grid(True)
ax[4].legend()

plt.tight_layout() # This will adjust the spacing between the subplots of the figure to ensure no overlapping 
plt.show()

## Final block ends.Enjoy!
####################
