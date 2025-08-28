import { notFound } from 'next/navigation';
import fs from 'fs';
import path from 'path';
import styles from './questionPage.module.css';

export async function generateStaticParams() {
  const questionsDir = path.join(process.cwd(), 'data/questions/nrb');
  const filenames = fs.readdirSync(questionsDir);

  return filenames.map((filename) => ({
    slug: filename.replace('.json', ''),
  }));
}

async function getQuestionData(slug: string) {
  const filePath = path.join(process.cwd(), 'data/questions/nrb', `${slug}.json`);
  
  try {
    const fileContents = fs.readFileSync(filePath, 'utf8');
    return JSON.parse(fileContents);
  } catch (error) {
    return null;
  }
}

export default async function QuestionPage({ params }: { params: { slug: string } }) {
  const questionData = await getQuestionData(params.slug);

  if (!questionData) {
    notFound();
  }

  return (
    <div className={styles.container}>
    <div className={styles.qnSetTitle}>
      <div className={styles.infoContainer}>
        <h1 className={styles.title}>{questionData.title}</h1>
        <div className={styles.questionSet}>
          <p className={styles.infoItem}><span className={styles.infoLabel}>Subject: {questionData.subject}</span> </p>
          <p className={styles.infoItem}><span className={styles.infoLabel}>Date Asked: {questionData.date_asked}</span></p>
          <p className={styles.infoItem}><span className={styles.infoLabel}>Time: {questionData.time}</span></p>
          <p className={styles.infoItem}><span className={styles.infoLabel}>Full Marks: {questionData.full_marks}</span></p>
          {questionData.pass_marks && <p className={styles.infoItem}><span className={styles.infoLabel}>Pass Marks:</span> {questionData.pass_marks}</p>}
        </div>
      </div>
        {Object.entries(questionData.questions).map(([key, question]: [string, any]) => (
          <div key={key} className={styles.question}>
            <span className={styles.questionNumber}> {key.replace('q_', '')}.  </span> 

            <span className={styles.questionContent}> {question.english}</span>
            <span className={styles.questionContent}> {question.nepali}</span>
            <span className={styles.questionMarks}>{question.weight} Marks</span> 

          </div>
        ))}
      </div>
    </div>
  );
}
