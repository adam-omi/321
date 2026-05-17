import { apiClient } from './client';
import type { PredictionRequest, PredictionResponse } from '../types/prediction';

export async function createPrediction(payload: PredictionRequest): Promise<PredictionResponse> {
  const response = await apiClient.post<PredictionResponse>('/predictions', payload);
  return response.data;
}
