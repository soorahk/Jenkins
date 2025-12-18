import os
import scipy.io.wavfile as wav
import numpy as np
import matplotlib.pyplot as plt


def read_audio_file(file_path):
    """Read the audio file and return the sample rate and data."""
    sample_rate, audio_data = wav.read(file_path)
    print(f"Sample Rate: {sample_rate}, Data Shape: {audio_data.shape}")
    return sample_rate, audio_data


def frame_audio_data(audio_data, frame_length):
    """Divide the audio data into overlapping frames."""
    frames = []
    for i in range(0, int(len(audio_data) / (frame_length // 2)) - 1):
        frame = audio_data[int(i * (frame_length // 2)):int(i * (frame_length // 2) + frame_length)]
        frames.append(frame)
    return np.array(frames)


def apply_hamming_window(frames, window_length):
    """Apply a Hamming window to each frame."""
    hamming_window = np.hamming(window_length)
    return frames * hamming_window


def compute_dft(frames):
    """Compute the Discrete Fourier Transform (DFT) of each frame."""
    dft_frames = [np.fft.fft(frame) for frame in frames]
    return np.array(dft_frames)


def spectral_subtraction(dft_magnitude, noise_estimate_magnitude):
    """Perform spectral subtraction to estimate the clean magnitude spectrum."""
    estimated_magnitude = dft_magnitude - 2 * noise_estimate_magnitude
    estimated_magnitude[estimated_magnitude < 0] = 0
    return estimated_magnitude


def reconstruct_audio(estimated_magnitude, dft_phase, frame_length):
    """Reconstruct the audio signal from the estimated magnitude and original phase."""
    estimated_dft = estimated_magnitude * np.exp(1j * dft_phase)
    ift_frames = [np.fft.ifft(frame) for frame in estimated_dft]

    reconstructed_audio = []
    reconstructed_audio.extend(np.real(ift_frames[0][:frame_length // 2]))
    for i in range(len(ift_frames) - 1):
        overlap = np.real(ift_frames[i][frame_length // 2:] + ift_frames[i + 1][:frame_length // 2])
        reconstructed_audio.extend(overlap)
    reconstructed_audio.extend(np.real(ift_frames[-1][frame_length // 2:]))
    return np.array(reconstructed_audio)


def plot_audio_signals(original_audio, filtered_audio, output_file):
    """Plot and save the original and filtered audio signals."""
    plt.figure(figsize=(10, 6))
    plt.plot(np.linspace(0, len(original_audio), len(original_audio)), original_audio, label='Original', color="orange")
    plt.plot(np.linspace(0, len(filtered_audio), len(filtered_audio)), filtered_audio, label='Filtered', color="purple")
    plt.legend(fontsize=12)
    plt.title('Spectral Subtraction Method', fontsize=15)
    plt.savefig(output_file)
    plt.show()  # Display the plot


def save_audio_file(file_path, sample_rate, audio_data):
    """Save the processed audio data to a new file."""
    wav.write(file_path, sample_rate, audio_data.astype(np.int16))
    print(f"Saved filtered audio to: {file_path}")


def main():
    file_path = input("Enter the file path: ")
    frame_length = 400

    sample_rate, audio_data = read_audio_file(file_path)

    frames = frame_audio_data(audio_data, frame_length)
    windowed_frames = apply_hamming_window(frames, frame_length)

    dft_frames = compute_dft(windowed_frames)
    dft_magnitude = np.abs(dft_frames)
    dft_phase = np.angle(dft_frames)

    noise_estimate_magnitude = np.mean(dft_magnitude, axis=0)

    estimated_magnitude = spectral_subtraction(dft_magnitude, noise_estimate_magnitude)
    filtered_audio = reconstruct_audio(estimated_magnitude, dft_phase, frame_length)

    output_audio_file = f"(Filtered_Audio){os.path.basename(file_path)}"
    save_audio_file(output_audio_file, sample_rate, filtered_audio)

    output_plot_file = f"{os.path.basename(file_path)}(Spectral_Subtraction_Graph).jpg"
    plot_audio_signals(audio_data, filtered_audio, output_plot_file)


if __name__ == "__main__":
    main()
