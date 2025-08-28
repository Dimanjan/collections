import Link from 'next/link';
import fs from 'fs';
import path from 'path';

const Page: React.FC = () => {
  const questionsDir = path.join(process.cwd(), 'data/questions/nrb');
  
  const questionSets = fs.readdirSync(questionsDir).map((filename) => {
    const slug = filename.replace('.json', '');
    const title = slug.replace(/-/g, ' ');
    return { slug, title };
  });

  return (
    <div>
      <h1>NRB Preparation</h1>
      <ul>
        {questionSets.map((set) => (
          <li key={set.slug}>
            {/* Ensure slug is valid and href is passed correctly */}
            <Link href={`/nrb/${set.slug}`}>
              {set.title}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default Page;
