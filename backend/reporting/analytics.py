from typing import Dict, List, Any
from backend.utils.database import Database

class Analytics:
    def __init__(self):
        self.db = Database()

    def get_user_analytics(self, user_id: int) -> Dict[str, Any]:
        stats = self.db.get_statistics(user_id)
        reports = self.db.get_analysis_reports(user_id)

        scores = [r['ats_score'] for r in reports if r.get('ats_score')]
        trend = self._calculate_trend(scores)

        return {
            'total_resumes': stats['total_resumes'],
            'total_analyses': stats['total_analyses'],
            'average_score': stats['average_score'],
            'best_score': max(scores) if scores else 0,
            'latest_score': scores[0] if scores else 0,
            'score_trend': trend,
            'score_history': scores[:10],
            'improvement': round(scores[0] - scores[-1], 2) if len(scores) >= 2 else 0
        }

    def _calculate_trend(self, scores: List[float]) -> str:
        if len(scores) < 2:
            return 'neutral'
        diff = scores[0] - scores[-1]
        if diff > 5: return 'improving'
        elif diff < -5: return 'declining'
        return 'stable'

    def get_skill_distribution(self, user_id: int) -> Dict[str, int]:
        resumes = self.db.get_user_resumes(user_id)
        skill_count = {}
        for resume in resumes:
            parsed = self.db.get_parsed_data(resume['id'])
            if parsed and parsed.get('skills'):
                try:
                    skills = eval(parsed['skills'])
                    for s in skills:
                        skill_count[s] = skill_count.get(s, 0) + 1
                except Exception:
                    pass
        return dict(sorted(skill_count.items(), key=lambda x: x[1], reverse=True)[:20])

    def get_score_breakdown_chart_data(self, report: Dict) -> Dict:
        breakdown = report.get('score_breakdown', {})
        labels = [k.replace('_', ' ').title() for k in breakdown if k != 'overall']
        values = [breakdown[k] for k in breakdown if k != 'overall']
        return {'labels': labels, 'values': values}