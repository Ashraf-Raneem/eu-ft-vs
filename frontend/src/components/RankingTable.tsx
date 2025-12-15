// src/components/RankingTable.tsx
import React from 'react';
import { TeamStanding } from '../types/League';
import '../Ranking.css'// Don't forget to create this CSS file

interface RankingTableProps {
  teams: TeamStanding[];
}

const RankingTable: React.FC<RankingTableProps> = ({ teams }) => {
    return (
        <table className="ranking-table">
      <thead>
        <tr>
          <th>Pos</th>
          <th>Team</th>
          <th>League Position</th>
          <th>Games Played</th> {/* Games Played */}
          <th>Points</th> {/* Points */}
          <th>Goal Difference</th>  {/* Goal Difference */}
        </tr>
      </thead>
      <tbody>
        {teams.map((team) => (
          <tr key={team.teamName}>
            <td>{team.position}</td>
            <td className='ranking-table-team-header'><img src={team.teamCrest}></img><p>{team.teamName}</p></td>
            <td>{team.leaguePosition}</td>
            <td>{team.gamesPlayed}</td>
            <td>{team.points}</td>
            <td>{team.goalDifference > 0 ? `+${team.goalDifference}` : team.goalDifference}</td>
          </tr>
        ))}
      </tbody>
    </table>
    )   
}

export default RankingTable;