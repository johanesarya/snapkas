const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

export const fetchTransactions = async () => {
  const response = await fetch(`${API_URL}/transactions`);
  if (!response.ok) throw new Error('Failed to fetch transactions');
  return response.json();
};

export const fetchDashboardSummary = async () => {
  const response = await fetch(`${API_URL}/dashboard/summary`);
  if (!response.ok) throw new Error('Failed to fetch summary');
  return response.json();
};

export const fetchExpensesByCategory = async () => {
  const response = await fetch(`${API_URL}/dashboard/expenses-by-category`);
  if (!response.ok) throw new Error('Failed to fetch expenses by category');
  return response.json();
};
