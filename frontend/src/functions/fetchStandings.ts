// Example fetchStandings function to pass to LeagueStandings component
import { TeamStanding } from '../types/League'; // Make sure to import your interface

/**
 * Fetches the European football standings data from the Flask backend.
 * @returns A promise that resolves to an array of TeamStanding objects.
 */
const fetchStandings = async (): Promise<TeamStanding[]> => {
  // --- UPDATED URL HERE ---
  const API_URL = 'http://127.0.0.1:5000/api/standings'; 
  // -------------------------

  try {
    const response = await fetch(API_URL);

    if (!response.ok) {
      // Throw an error if the HTTP status is not 2xx
      throw new Error(`HTTP error! Status: ${response.status} - Failed to fetch data from backend.`);
    }

    // Assert the response data to match the TeamStanding[] type
    const data: TeamStanding[] = await response.json(); 
    return data;
  } catch (error) {
    console.error("Error fetching standings:", error);
    // You might want to throw the error or return an empty array based on your error handling policy
    throw error; 
  }
};

// You can now export this function for use in LeagueStandings.tsx
export default fetchStandings;